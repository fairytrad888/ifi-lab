#!/usr/bin/env python3
"""Evidence engine: every session, rank ~1,230 stocks on each registered signal, freeze the ranks, and score old ranks
against what happened next. Signals are confirmed or dropped by a sequential test, so an answer comes as soon as the
evidence allows. Paper research only: places no orders, reads no accounts.
  python -m ecosystem.engine --out DIR [--asof YYYY-MM-DD] [--no-snapshot]"""
import argparse, json, os, time, warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, yfinance as yf
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
K = 15                                      # peers per stock
HZ = (3, 5, 10, 20, 40)                     # scoring horizons, sessions; 5 decides, the rest inform
LINK, UP, DOWN, MIN_N = 0.03, np.log(.8 / .01), np.log(.2 / .99), 15
# Frozen registry. Higher rank = expected to do better. own = controls that ARE the signal, so they are not removed.
# noise = daily standard deviation of a 5-session link used by the test. prior = what the 2010-2026 replay said.
SIGNALS = {
    "paused_leader": dict(own=("mom", "rel21"), noise=.125, prior="replay yes", say="12-month leader of its peers, resting in the last month"),
    "peers_moved_first": dict(own=("rel21",), noise=.125, prior="replay yes", say="its closest movers ran, it has not yet"),
    "short_pause": dict(own=("rel5", "rel21"), noise=.125, prior="replay yes", say="fell behind peers in the last 5 sessions"),
    "growth": dict(own=(), noise=.125, prior="untested", say="faster sales and earnings growth"),
    "growth_in_hot_themes": dict(own=(), noise=.20, prior="untested", say="same, only inside the leading fifth of themes"),
    "margin": dict(own=(), noise=.125, prior="untested", say="higher operating margin"),
    "estimates_up_7d": dict(own=(), noise=.125, prior="untested", say="profit estimates raised in the last 7 days"),
    "estimates_up_30d": dict(own=(), noise=.125, prior="untested", say="profit estimates raised in the last 30 days"),
    "analysts_agree": dict(own=(), noise=.125, prior="untested", say="more analysts raising than cutting, 30 days"),
    "low_short_interest": dict(own=(), noise=.125, prior="untested", say="fewer shares sold short"),
    "defended": dict(own=(), noise=.125, prior="replay no", say="held up on the market's down days"),
    "buying_volume": dict(own=(), noise=.125, prior="replay weak", say="more of its volume on up days"),
}
# chance that a top-fifth theme is out of the top fifth 10 sessions later (fit on 2009-2026, walk-forward AUC 0.78)
FADE = dict(b0=.1122, margin=-1.5843, roll=.8028, last10=-.0811, last21=-.0836, age=-.0873)
roll = lambda a, n, f="mean": getattr(pd.DataFrame(a).rolling(n, min_periods=max(2, int(n * .8))), f)().values
prank = lambda x: pd.Series(x).rank(pct=True).values


def expected_session(now):
    """The last US session whose close is at least 30 minutes old, by the NYSE holiday rules."""
    from pandas.tseries.holiday import AbstractHolidayCalendar, GoodFriday, Holiday, USLaborDay, USMartinLutherKingJr, USMemorialDay, USPresidentsDay, USThanksgivingDay, nearest_workday, sunday_to_monday
    class NYSE(AbstractHolidayCalendar):
        rules = [Holiday("New Year", month=1, day=1, observance=sunday_to_monday), USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay, Holiday("Juneteenth", month=6, day=19, observance=nearest_workday),
                 Holiday("July 4", month=7, day=4, observance=nearest_workday), USLaborDay, USThanksgivingDay, Holiday("Christmas", month=12, day=25, observance=nearest_workday)]
    d = now.tz_localize(None).normalize(); off = NYSE().holidays(d - pd.Timedelta(days=15), d + pd.Timedelta(days=5))
    if now.hour * 60 + now.minute < 990: d -= pd.Timedelta(days=1)
    while d.weekday() > 4 or d in off: d -= pd.Timedelta(days=1)
    return str(d.date())


def fetch(symbols, start, end):
    parts = []
    for i in range(0, len(symbols), 100):
        for k in range(3):
            d = yf.download(symbols[i:i + 100], start=start, end=end, progress=False, auto_adjust=True, threads=4)
            if len(d) and d["Close"].iloc[-5:].notna().any().mean() > .8: break
            time.sleep(20 * (k + 1))
        parts.append(d)
    x = pd.concat(parts, axis=1)
    return {f: x[f].T.groupby(level=0).first().T for f in ("Open", "High", "Low", "Close", "Volume")}


def features(X, uni, t=None):
    """Everything known at the close of row t (default last). Uses no row after t."""
    ix = X["Close"]["SPY"].dropna().index
    if t is not None: ix = ix[:t + 1] if t >= 0 else ix[:t]
    sym = [s for s in uni.symbol if s in X["Close"]]
    C, V = (X[f].loc[ix, sym].values.astype(float) for f in ("Close", "Volume")); spy = X["Close"]["SPY"].loc[ix].values
    T, N = C.shape; lc = np.log(C); r = np.vstack([np.full(N, np.nan), np.clip(np.diff(lc, axis=0), -.7, .7)]); m = np.r_[np.nan, np.diff(np.log(spy))]
    dv = roll(C * V, 21, "median"); okh = (dv >= 10e6) & (C >= 5) & np.isfinite(np.vstack([np.full((260, N), np.nan), C[:-260]])); ok = okh[-1]
    mon = ix.year * 12 + ix.month; q = max(i for i in range(1, T) if mon[i] != mon[i - 1])      # peers refresh monthly
    a = np.flatnonzero(okh[q - 1]); mt = np.nanmean(np.where(okh, r, np.nan), axis=1, keepdims=True)
    A = np.nan_to_num(np.clip(r[q - 126:q][:, a] - mt[q - 126:q], -.12, .12)); A = A - A.mean(0); A /= np.linalg.norm(A, axis=0) + 1e-9
    c = A.T @ A; np.fill_diagonal(c, -9); peers = np.full((N, K), -1); peers[a] = a[np.argpartition(-c, K, axis=1)[:, :K]]; has = peers[:, 0] >= 0
    pm = lambda x: np.where(has, np.nanmean(np.asarray(x, float)[peers], axis=1), np.nan)
    s = lambda n, e=T: np.where(np.isfinite(r[e - n:e]).sum(0) >= int(n * .8), np.nanmean(r[e - n:e], 0) * n, np.nan)
    own = {n: s(n) for n in (5, 10, 21, 63, 126, 252)}; pe = {n: pm(own[n]) for n in own}; mk = {n: np.nanmean(own[n][ok]) for n in own}
    rel = {n: own[n] - pe[n] for n in own}; mom = (own[252] - own[21]) - (pe[252] - pe[21])
    th63 = pe[63] - mk[63]; th126 = (pe[126] - pe[21]) - (mk[126] - mk[21])
    rr, mm = r[-252:], m[-252:, None]; beta = np.clip((np.nanmean(rr * mm, 0) - np.nanmean(rr, 0) * mm.mean()) / mm.var(ddof=1), 0, 3)
    down = m[-21:] < 0; e = r - beta * m[:, None]; rk = lambda x: prank(np.where(ok & has, x, np.nan))
    d = pd.DataFrame(dict(symbol=sym, ok=ok & has & np.isfinite(rel[63]), close=C[-1], beta=beta, size=np.log(np.nanmedian((C * V)[-63:], 0)), vol=np.nanstd(r[-63:], 0),
                          mom=mom + th126, th63=th63, rel21=rel[21], rel5=rel[5], rel63=rel[63]))
    d["paused_leader"] = rk(mom) - rk(rel[21]); d["peers_moved_first"] = rk(pm(rel[21])) - rk(rel[21]); d["short_pause"] = -rel[5]
    d["defended"] = np.nansum(e[-21:][down], 0); d["buying_volume"] = np.nansum(np.where(r[-63:] > 0, V[-63:], 0), 0) / np.nansum(V[-63:], 0)
    d["movers"] = [" ".join(sym[j] for j in p) if p[0] >= 0 else "" for p in peers]
    d["peers"] = [" ".join(sym[j] for j in p[:6]) if p[0] >= 0 else "" for p in peers]
    d = d.merge(uni, on="symbol", how="left"); d["hot"] = rk(th63) >= .8
    # industry themes
    g = d.sub_industry.values; names = sorted(n for n in pd.unique(d.sub_industry.dropna()) if (ok & (g == n)).sum() >= 5)
    Xt = np.column_stack([np.nanmean(np.where(okh[:, g == n], r[:, g == n], np.nan), axis=1) for n in names]) - mt
    cu = np.nan_to_num(Xt).cumsum(0); S = lambda n: cu[-1] - cu[-1 - n]
    h63 = np.array([cu[i] - cu[i - 63] for i in range(T - 130 if T > 400 else 263 + 63, T)]); top = pd.DataFrame(h63).rank(axis=1, pct=True).values >= .8
    age = np.array([next((j for j in range(len(top)) if not top[-1 - j, k]), len(top)) for k in range(len(names))])
    sd = np.nanstd(Xt[-63:], axis=0, ddof=1); ro = cu[-44] - cu[-64]; cut = np.quantile(S(63), .8)
    lg = FADE["b0"] + FADE["margin"] * (S(63) - cut) / (sd * 20 ** .5) + FADE["roll"] * ro / (sd * 20 ** .5) + FADE["last10"] * S(10) / (sd * 10 ** .5) + FADE["last21"] * S(21) / (sd * 21 ** .5) + FADE["age"] * np.log1p(age)
    th = pd.DataFrame(dict(theme=names, members=[int((ok & (g == n)).sum()) for n in names], r5=100 * S(5), r10=100 * S(10), r21=100 * S(21), r63=100 * S(63), rank63=prank(S(63)), rank21=prank(S(21)), rank10=prank(S(10)),
                           days_leading=age, was_leading=top[-11], p_exit10=np.where(top[-1], 1 / (1 + np.exp(-lg)), np.nan)))
    lead = th.days_leading > 0
    th["state"] = np.select([lead & (th.p_exit10 < .5), lead, ~lead & th.was_leading, ~lead & (th.rank21 >= .8) & (th.rank10 >= .6), th.rank63 <= .2], ["LEADING", "LEADING, LIKELY TO EXIT", "JUST LOST LEAD", "ARRIVING", "LAGGING"], "middle")
    return ix[-1], d, th


def snapshot(symbols):
    rows = []
    def one(s):
        for k in range(3):
            try:
                t = yf.Ticker(s); i = t.info; o = dict(symbol=s, **{q: i.get(q) for q in ("revenueGrowth", "earningsGrowth", "operatingMargins", "shortPercentOfFloat", "mostRecentQuarter", "numberOfAnalystOpinions")})
                try:
                    a, b = t.eps_trend, t.eps_revisions
                    for p in ("0y", "+1y"):
                        for f in ("current", "7daysAgo", "30daysAgo"): o[f"{p}_{f}"] = a.loc[p, f]
                    o["up30"], o["down30"] = b.loc["0y", "upLast30days"], b.loc["0y", "downLast30days"]
                except Exception: pass
                if i.get("operatingMargins") is not None or "0y_current" in o: rows.append(o)
                return
            except Exception as e: time.sleep(20 * (k + 1) if "Too Many" in str(e) or "429" in str(e) else 2)
    with ThreadPoolExecutor(5) as p: list(p.map(one, symbols))
    return pd.DataFrame(rows)


def add_fundamentals(d, f):
    cols = [k for k in SIGNALS if k not in d]
    if f is None or not len(f):
        for k in cols: d[k] = np.nan
        return d
    f = f.set_index("symbol").reindex(d.symbol); n = lambda k: pd.to_numeric(f[k], errors="coerce").values if k in f else np.full(len(d), np.nan)
    rk = lambda x: prank(np.where(d.ok, x, np.nan)); two = lambda a, b: np.where(np.isfinite(a) | np.isfinite(b), np.nanmean([a, b], axis=0), np.nan)
    d["growth"] = two(rk(n("revenueGrowth")), rk(n("earningsGrowth"))); d["growth_in_hot_themes"] = np.where(d.hot, d.growth, np.nan)
    d["margin"] = n("operatingMargins"); d["low_short_interest"] = -n("shortPercentOfFloat")
    ch = lambda p, w: np.clip((n(f"{p}_current") - n(f"{p}_{w}daysAgo")) / np.maximum(np.abs(n(f"{p}_{w}daysAgo")), .1), -1, 1)
    d["estimates_up_7d"] = two(ch("0y", 7), ch("+1y", 7)); d["estimates_up_30d"] = two(ch("0y", 30), ch("+1y", 30))
    d["analysts_agree"] = (n("up30") - n("down30")) / np.maximum(n("up30") + n("down30"), 3)
    return d


def zrank(x):
    x = pd.Series(np.asarray(x, float)).rank().values; x = x - np.nanmean(x); return x / (np.nanstd(x) + 1e-9)


CTL = ("beta", "size", "vol", "mom", "th63", "rel21", "rel5")
def clean(d, y, x=None, own=()):
    """Remove market sensitivity, size, volatility, momentum, theme strength and sector. Returns link (or cleaned move)."""
    g = d.ok.values & np.isfinite(y) & (np.isfinite(x) if x is not None else True)
    if g.sum() < 80: return np.nan if x is not None else np.full(len(d), np.nan)
    q = d[g]; A = np.column_stack([zrank(q[k]) for k in CTL if k not in own] + [pd.get_dummies(q.sector).values.astype(float)]); Q, _ = np.linalg.qr(np.nan_to_num(A))
    if x is None: v = y[g] - Q @ (Q.T @ y[g]); o = np.full(len(d), np.nan); o[g] = v; return o
    u, v = zrank(y[g]), zrank(x[g]); u, v = u - Q @ (Q.T @ u), v - Q @ (Q.T @ v)
    return np.nan if v @ v < 1e-6 * len(v) else float(u @ v / np.sqrt((u @ u) * (v @ v)))


def outcome(X, syms, day, h):
    """Next open after `day` to the close h sessions after `day`; None until that close exists."""
    ix = X["Close"]["SPY"].dropna().index; i = ix.get_loc(pd.Timestamp(day))
    if i + h >= len(ix): return None
    return np.log(X["Close"].iloc[X["Close"].index.get_loc(ix[i + h])].reindex(syms).values.astype(float) / X["Open"].iloc[X["Open"].index.get_loc(ix[i + 1])].reindex(syms).values.astype(float))


def nw_sd(v, L):
    v = v - v.mean(); s = v @ v / len(v)
    for l in range(1, min(L, len(v) - 1) + 1): s += 2 * (1 - l / (L + 1)) * (v[l:] @ v[:-l]) / len(v)
    return np.sqrt(max(s, 0))


def decide(x, noise):
    """Sequential test on daily 5-session links: is the true link at least 3%, or nothing? The first crossing stands."""
    llr, n, best = 0., len(x), ("collecting", None)
    sg = max(noise, nw_sd(x, 20)) if n >= 40 else noise                    # a noisier live record slows the decision
    for i, v in enumerate(x, 1):
        llr += (v * LINK - LINK ** 2 / 2) / sg ** 2
        if best[1] is None and i >= MIN_N and llr >= UP: best = ("CONFIRMED", i)
        if best[1] is None and i >= MIN_N and llr <= DOWN: best = ("TOO WEAK", i)
    return best[0], llr, best[1] or 0


def big_moves(X, syms, ok):
    """Daily move vs the average stock, and big moves: 5 points and 3 normal days, none in the 10 sessions before."""
    C = X["Close"].loc[X["Close"]["SPY"].dropna().index, list(syms)].astype(float); r = C.pct_change(fill_method=None).clip(-.9, 3)
    e = r.sub(r.loc[:, np.asarray(ok)].clip(-.5, .5).mean(axis=1), axis=0); sd = e.rolling(63, min_periods=40).std().shift(1)
    h = pd.DataFrame(np.where((e.abs() >= .05) & (e.abs() >= 3 * sd), np.sign(e), 0), e.index, e.columns)
    return e, h, h.where((h != 0).astype(float).shift(1).rolling(10, min_periods=1).sum() == 0, 0)


def early_read(X, d):
    """Session 1: who just broke away. Session 2: does the move belong to the THEME (its 15 closest movers) or the INDIVIDUAL."""
    e, _, new = big_moves(X, d.symbol, d.ok); V = X["Volume"].reindex(e.index)[list(d.symbol)]; q = d.set_index("symbol"); rows = []
    for k in (2, 1):
        t = len(e) - k; mv = (1 + e.iloc[t:]).prod(min_count=k) - 1
        for s in new.columns[(new.iloc[t] != 0) & d.ok.values]:
            g = new.iloc[t][s]; a = mv.reindex(q.movers[s].split()).dropna() * g; br, av = (a > 0).mean(), a.mean()
            rows.append(dict(session=k, symbol=s, name=q.name_[s] if "name_" in q else "", sub_industry=q.sub_industry[s], direction="up" if g > 0 else "down", move=100 * mv[s], movers_with_it=100 * br, movers_avg=100 * av * g,
                             volume=V.iloc[t][s] / V.iloc[max(0, t - 21):t][s].mean(), read="THEME" if br >= .7 and av >= .005 * k else "INDIVIDUAL" if br <= .5 else "UNCLEAR", peers=q.peers[s]))
    return pd.DataFrame(rows, columns="session symbol name sub_industry direction move movers_with_it movers_avg volume read peers".split())


def early_table(out, X):
    p = out / "early_calls.csv"
    if not p.exists(): return []
    c = pd.read_csv(p); L = []
    for by, g in c.groupby("by"): L += [f"**By {by}:**", "", *early_score(g, out, X), ""]
    return L


def mood_table(out, X):
    """Grok's reading of the crowd on X. Bullish counts as up, bearish as down; early and crowded are scored apart."""
    p = out / "sentiment.csv"
    if not p.exists(): return []
    c = pd.read_csv(p); c = c[c.direction.isin(["up", "down"])]; L = []
    for k, g in c.groupby(["stage", "mood"]): L += [f"**{k[1]}, {k[0]}:**", "", *early_score(g, out, X), ""]
    return L


def early_score(calls, out, X):
    """Calls made before a move (early_calls.csv: day,by,symbol,scope,direction,sign,...). Counts big moves in the next 10
    sessions, right way and wrong way, against five twins of the same sector and volatility over the same days."""
    a = []
    days, last, seen = X["Close"]["SPY"].dropna().index, {}, []
    for r in calls.sort_values("day").itertuples():               # a repeat within 10 sessions is the same call
        i = days.searchsorted(pd.Timestamp(r.day)); k = (r.symbol, str(r.direction).lower())
        if k not in last or i - last[k] > 10: last[k] = i; seen.append(r)
    for q, g in pd.DataFrame(seen).groupby("day"):
        f = out / "ranks" / f"{q}.csv.gz"
        if not f.exists(): continue
        z = pd.read_csv(f); z = z[z.ok & z.symbol.isin(X["Close"].columns)].reset_index(drop=True); _, h, _ = big_moves(X, z.symbol, np.ones(len(z), bool)); w = h.loc[h.index > pd.Timestamp(q)].iloc[:10]
        if not len(w): continue
        first = w.where(w != 0).bfill().iloc[0].fillna(0); y = outcome(X, z.symbol, q, 10); c = pd.Series(clean(z, y), z.symbol) if y is not None else None
        for r in g.itertuples():
            if r.symbol not in first.index: continue
            i = z.index[z.symbol == r.symbol][0]; tw = z[(z.sector == z.sector[i]) & ~z.symbol.isin(g.symbol)]; tw = tw.assign(k=(tw.vol - z.vol[i]).abs()).nsmallest(5, "k").symbol; sg = 1 if str(r.direction).lower() == "up" else -1
            a.append((len(w), first[r.symbol] == sg, first[r.symbol] == -sg, (first[tw] == sg).mean(), (first[tw] == -sg).mean(), sg * 100 * c[r.symbol] if c is not None else np.nan))
    if not a: return ["Calls logged; no session since then yet."]
    t = pd.DataFrame(a, columns="age hit miss thit tmiss ret".split()).astype(float); n = len(t); ed = (t.hit - t.miss) - (t.thit - t.tmiss)
    L = [f"{n} calls, {int((t.age >= 10).sum())} with all 10 sessions done.", "", "| | Big move the right way | Big move the wrong way |", "|---|---|---|", f"| Calls | {100 * t.hit.mean():.0f}% | {100 * t.miss.mean():.0f}% |", f"| Similar stocks, same days | {100 * t.thit.mean():.0f}% | {100 * t.tmiss.mean():.0f}% |",
         "", f"Net edge {100 * ed.mean():+.1f} points" + (f" (t {ed.mean() / (ed.std() / n ** .5):+.1f}, treats calls as independent)" if n > 5 and ed.std() > 0 else "")]
    if t.ret.notna().any(): L.append(f"Return over 10 sessions vs comparable stocks, in the called direction: {t.ret.mean():+.2f}% ({int(t.ret.notna().sum())} calls)")
    return L


def cause_table(out, X):
    """Cause labels (cause_labels.csv: day,by,symbol,cause,lasting,scope), scored blind: did the move keep going or reverse?"""
    p = out / "cause_labels.csv"
    if not p.exists(): return []
    rows = []
    for q, g in pd.read_csv(p).drop_duplicates(["day", "symbol"]).groupby("day"):
        mv = [pd.read_csv(out / k / f"{q}.csv").set_index("symbol").move for k in ("events", "misses") if (out / k / f"{q}.csv").exists()]
        if not mv or not (out / "ranks" / f"{q}.csv.gz").exists(): continue
        mv = pd.concat(mv); mv = mv[~mv.index.duplicated()]; z = pd.read_csv(out / "ranks" / f"{q}.csv.gz")
        for h in (5, 10, 20):
            y = outcome(X, z.symbol, q, h)
            if y is None: continue
            res = pd.Series(clean(z, y), index=z.symbol); rows += [(r.cause, r.lasting, getattr(r, "scope", "not given"), h, 100 * np.sign(mv.get(r.symbol, np.nan)) * res.get(r.symbol, np.nan)) for r in g.itertuples()]
    if not rows: return ["Labels logged; none has 5 sessions of results yet."]
    t = pd.DataFrame(rows, columns=["cause", "lasting", "scope", "h", "go"]).dropna(); L = ["| Cause | Sessions after | Cases | Kept going (+) or reversed (-) | t |", "|---|---|---|---|---|"]
    for (c, h), g in [*t.groupby(["cause", "h"]), *t.assign(lasting="judged lasting: " + t.lasting.astype(str)).groupby(["lasting", "h"]), *t.assign(scope="Scope read: " + t.scope.astype(str)).groupby(["scope", "h"])]: L.append(f"| {c} | {h} | {len(g)} | {g.go.mean():+.2f}% | {g.go.mean() / (g.go.std() / len(g) ** .5) if len(g) > 2 else float('nan'):+.1f} |")
    return L


def rank_days(out): return sorted(p.name[:10] for p in (out / "ranks").glob("*.csv.gz"))


def run(out, asof=None, snap=True, X=None):
    out = Path(out); [(out / k).mkdir(parents=True, exist_ok=True) for k in ("ranks", "themes", "snapshots", "misses", "events", "reports")]
    uni = pd.read_csv(HERE / "universe.csv"); end = pd.Timestamp(asof) if asof else pd.Timestamp.now(tz="America/New_York").tz_localize(None).normalize()
    now = pd.Timestamp.now(tz="America/New_York")
    if asof is None and now.weekday() < 5 and 570 <= now.hour * 60 + now.minute < 990: raise SystemExit("market hours: ranks are only written between 16:30 and the next 9:30 ET")
    if X is None:
        want = expected_session(now) if asof is None else None                  # Yahoo can be hours late with a new close: wait for it
        for k in range(9):
            if k: time.sleep(300)
            if want and k:
                t = fetch(["SPY", *uni.symbol[::25]], str((end - pd.Timedelta(days=10)).date()), str((end + pd.Timedelta(days=1)).date()))["Close"]
                if want not in t.index.strftime("%Y-%m-%d") or t.loc[want].notna().mean() < .9 or pd.isna(t.loc[want, "SPY"]): print("still waiting for", want, flush=True); continue
            X = fetch(["SPY", *uni.symbol], str((end - pd.Timedelta(days=800)).date()), str((end + pd.Timedelta(days=1)).date())); c = X["Close"]; got = c.index.strftime("%Y-%m-%d")
            if want is None or (want in got and c.loc[want].notna().mean() >= .9 and pd.notna(c.loc[want, "SPY"])): break
            print(f"prices for {want} are not complete yet (try {k + 1})", flush=True); X = None
        if X is None: raise SystemExit(f"no complete {want} prices after 40 minutes; nothing written")
    X = {k: v.loc[:end] for k, v in X.items()}; day, d, th = features(X, uni); D = str(day.date()); cover = float(d.ok.sum())
    stale = float(X["Close"].iloc[-1].notna().mean())
    if stale < .9: raise SystemExit(f"only {stale:.0%} of stocks have a {D} price; nothing written")
    new = D not in rank_days(out)
    # snapshots: a fresh one only when the run is for the latest close
    f = None; note = "none yet"
    if snap and new:
        s = snapshot(list(uni.symbol)); 
        if len(s) >= .6 * len(uni): s.to_csv(out / "snapshots" / f"{D}.csv.gz", index=False)
        else: print("snapshot too thin:", len(s))
    old = [p for p in sorted((out / "snapshots").glob("*.csv.gz")) if p.name[:10] <= D]
    if old and (day - pd.Timestamp(old[-1].name[:10])).days <= 7: f = pd.read_csv(old[-1]); note = f"{old[-1].name[:10]} ({len(f)} stocks)"
    d = add_fundamentals(d, f)
    if new:                                                                # ranks are written once and never revised
        keep = ["symbol", "ok", "close", "sector", "sub_industry", "hot", *CTL, "rel63", *SIGNALS, "peers"]
        d[keep].round(6).to_csv(out / "ranks" / f"{D}.csv.gz", index=False); th.round(4).to_csv(out / "themes" / f"{D}.csv", index=False)
    # score older ranks whose outcome is now known
    p = out / "scores.csv"; sc = pd.read_csv(p) if p.exists() else pd.DataFrame(columns=["day", "h", "signal", "link", "n"]); done = set(zip(sc.day, sc.h)); add = []
    for q in rank_days(out):
        z = None
        for h in HZ:
            if (q, h) in done: continue
            z = pd.read_csv(out / "ranks" / f"{q}.csv.gz") if z is None else z; y = outcome(X, z.symbol, q, h) if pd.Timestamp(q) >= X["Close"].index[0] else None
            if y is None: continue
            for k, v in SIGNALS.items():
                x = z[k].values.astype(float) if k in z else np.full(len(z), np.nan); add.append((q, h, k, clean(z, y, x, v["own"]), int((np.isfinite(x) & z.ok).sum())))
    if add: sc = pd.concat([sc, pd.DataFrame(add, columns=sc.columns)], ignore_index=True).sort_values(["day", "h", "signal"]); sc.round(5).to_csv(p, index=False)
    # verdicts
    ver = []
    for k, v in SIGNALS.items():
        a = {h: sc[(sc.signal == k) & (sc.h == h)].sort_values("day").link.dropna().astype(float).values for h in HZ}; st, llr, at = decide(a[5], v["noise"])
        ver.append(dict(signal=k, prior=v["prior"], state=st, sessions=len(a[5]), evidence=round(float(llr), 2), decided_at=at, **{f"link{h}": round(100 * a[h].mean(), 1) if len(a[h]) else np.nan for h in HZ}))
    ver = pd.DataFrame(ver); ver.to_csv(out / "verdicts.csv", index=False)
    # votes: a live-confirmed signal counts in full; a replay-proven one (true link near 1%, too small for the live test) is a half-vote tie-breaker
    vote = {r.signal: 1. if r.state == "CONFIRMED" else .5 for r in ver.itertuples() if r.state == "CONFIRMED" or r.prior == "replay yes"}; use = list(vote)
    # theme-exit calibration
    cal = []; days = X["Close"]["SPY"].dropna().index
    for q in rank_days(out):
        i = days.searchsorted(pd.Timestamp(q)); u = str(days[i + 10].date()) if i + 10 < len(days) else None
        if u and (out / "themes" / f"{u}.csv").exists():
            if "p_exit10" not in pd.read_csv(out / "themes" / f"{q}.csv", nrows=1): continue
            m = pd.read_csv(out / "themes" / f"{q}.csv").merge(pd.read_csv(out / "themes" / f"{u}.csv"), on="theme", suffixes=("", "_u")); m = m[m.p_exit10.notna()]; cal.append((m.p_exit10.mean(), (m.days_leading_u == 0).mean(), len(m)))
    # candidate list: only signals that have earned a vote
    state = dict(zip(th.theme, th.state)); d["theme_state"] = d.sub_industry.map(state).fillna("small group"); d["score"] = sum(w * np.nan_to_num(prank(np.where(d.ok, d[k], np.nan)), nan=.5) for k, w in vote.items()) / sum(vote.values())
    pool = d[d.ok & (d.hot | d.theme_state.isin(["LEADING", "ARRIVING"])) & ~d.theme_state.isin(["LEADING, LIKELY TO EXIT", "JUST LOST LEAD", "LAGGING"])]
    pick = pool.sort_values("score", ascending=False).groupby("sub_industry").head(2).head(10); pp = out / "picks.csv"
    if new: pd.concat(([pd.read_csv(pp)] if pp.exists() else []) + [pick.assign(day=D)[["day", "symbol", "sub_industry", "theme_state", "score", "close"]].round(4)]).to_csv(pp, index=False)
    pr = []
    if pp.exists():
        P = pd.read_csv(pp)
        for h in (5, 10, 20):
            v = []
            for q, z in P.groupby("day"):
                if pd.Timestamp(q) < X["Close"].index[0]: continue
                k = pd.read_csv(out / "ranks" / f"{q}.csv.gz"); y = outcome(X, k.symbol, q, h)
                if y is not None: res = pd.Series(clean(k, y), index=k.symbol); v.append(res.reindex(z.symbol).mean())
            if v: pr.append(f"{h} sessions: {100 * np.mean(v):+.2f}% per name vs comparable stocks ({len(v)} lists)")
    ev = early_read(X, d.rename(columns={"name": "name_"})); ev.round(2).to_csv(out / "events" / f"{D}.csv", index=False)
    # misses: the largest unexplained moves of the last 5 sessions and what we knew before them
    ix = X["Close"]["SPY"].dropna().index; _, b, _ = features(X, uni, len(ix) - 6); y = outcome(X, b.symbol, ix[-6], 5); b["move"] = 100 * (np.exp(clean(b, y)) - 1); b["raw"] = 100 * (np.exp(y) - 1)
    for k in ("paused_leader", "peers_moved_first", "short_pause", "defended"): b[k] = (100 * prank(np.where(b.ok, b[k], np.nan))).round()
    mi = pd.concat([b.dropna(subset="move").sort_values("move").tail(10).iloc[::-1], b.dropna(subset="move").sort_values("move").head(10)]); mi = mi[["symbol", "name", "sub_industry", "raw", "move", "paused_leader", "peers_moved_first", "short_pause", "defended", "peers"]].round(1); mi.to_csv(out / "misses" / f"{D}.csv", index=False)
    # report
    prev = [q for q in rank_days(out) if q < D]; alerts = []
    if prev:
        o = pd.read_csv(out / "themes" / f"{prev[-1]}.csv").set_index("theme").state
        for r in th.itertuples():
            w = o.get(r.theme); 
            if w is not None and w != r.state and {"LEADING", "ARRIVING", "JUST LOST LEAD", "LEADING, LIKELY TO EXIT"} & {r.state}: alerts.append(f"{r.theme}: {w} -> {r.state}")
    vf = out / "state.json"; was = json.loads(vf.read_text()) if vf.exists() else {}
    for r in ver.itertuples():
        if r.state != "collecting" and was.get(r.signal) != r.state: alerts.insert(0, f"SIGNAL {r.state}: {r.signal} after {r.decided_at} sessions")
    vf.write_text(json.dumps(dict(zip(ver.signal, ver.state)), indent=1))
    L = [f"# Ecosystem engine · close of {D}", "", f"{int(cover)} stocks ranked · fundamentals snapshot: {note} · paper research only", "", "## Changes since the last run", *([f"- {a}" for a in alerts] or ["- none"]), "", "## Themes (industry groups vs the average stock)",
         "| Theme | State | 63 sessions | 21 | 10 | Sessions leading | Chance it loses the lead in 10 |", "|---|---|---|---|---|---|---|"]
    od = ["LEADING", "ARRIVING", "LEADING, LIKELY TO EXIT", "JUST LOST LEAD"]
    for r in th[th.state.isin(od)].assign(o=lambda q: q.state.map(od.index)).sort_values(["o", "r63"], ascending=[True, False]).itertuples():
        L.append(f"| {r.theme} | {r.state} | {r.r63:+.1f}% | {r.r21:+.1f}% | {r.r10:+.1f}% | {r.days_leading or '-'} | {'' if np.isnan(r.p_exit10) else f'{100 * r.p_exit10:.0f}%'} |")
    if cal: q = np.array(cal); L += ["", f"Exit forecast check: expected {100 * np.average(q[:, 0], weights=q[:, 2]):.0f}% to lose the lead, {100 * np.average(q[:, 1], weights=q[:, 2]):.0f}% did."]
    L += ["", "## Paper list (max 2 per industry; votes: " + ", ".join(use) + ")", "| Stock | Industry | Theme state | Score | Growth rank | Closest movers |", "|---|---|---|---|---|---|"]
    gr = 100 * prank(np.where(d.ok, d.growth, np.nan)); d["gr"] = gr
    L += [f"| {r.symbol} | {r.sub_industry} | {r.theme_state} | {100 * r.score:.0f} | {'' if np.isnan(d.gr[r.Index]) else int(d.gr[r.Index])} | {r.peers} |" for r in pick.itertuples()] + ["", *(pr or ["No list has 5 sessions of results yet."])]
    L += ["", "## Signals (links are x100; +3 or more is what the test looks for)", "| Signal | Meaning | Replay | Verdict | Sessions | Evidence (drop at -1.6, confirm at +4.4) | 3 | 5 | 10 | 20 | 40 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    fm = lambda v: "" if pd.isna(v) else f"{v:+.1f}"
    L += [f"| {r.signal} | {SIGNALS[r.signal]['say']} | {r.prior} | {r.state} | {r.sessions} | {r.evidence:+.2f} | " + " | ".join(fm(getattr(r, f'link{h}')) for h in HZ) + " |" for r in ver.itertuples()]
    L += ["", "## Early read: does the move belong to the theme or to one stock?", "Big moves of the last two sessions vs the average stock. THEME = at least 70% of its 15 closest movers went with it. Past data: this read alone does not say what happens next; the cause has to.", "",
          "| Session | Stock | Industry | Move | Movers with it | Read | Volume vs usual | Closest movers |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r.session} | {r.symbol} | {r.sub_industry} | {r.move:+.1f}% | {r.movers_with_it:.0f}% ({r.movers_avg:+.1f}%) | {r.read}{' (first look)' if r.session == 1 else ''} | {r.volume:.1f}x | {r.peers} |" for r in ev.assign(a=ev.move.abs()).sort_values(["session", "a"], ascending=[True, False]).groupby("session").head(15).itertuples()] or ["| - | no big moves | | | | | | |"]
    L += ["", "## Early calls (made before the move)", *(early_table(out, X) or ["No calls logged yet."])]
    L += ["", "## Crowd mood on X, scored the same way", *(mood_table(out, X) or ["None logged yet."])]
    L += ["", "## Unexplained moves, last 5 sessions (cause to be found)", "Own move = after removing market, size, volatility, momentum, theme and sector.", "", "| Stock | Industry | Move | Own move | Closest movers |", "|---|---|---|---|---|"]
    L += [f"| {r.symbol} | {r.sub_industry} | {r.raw:+.1f}% | {r.move:+.1f}% | {r.peers} |" for r in mi.itertuples()]
    ct = cause_table(out, X); L += ["", "## Do causes matter?", *(ct or ["No labels yet."])]
    if (out / "research" / f"{D}.md").exists(): L += [(out / "research" / f"{D}.md").read_text().rstrip("\n")]
    txt = "\n".join(L) + "\n"; (out / "reports" / f"{D}.md").write_text(txt); (out / "LATEST.md").write_text(txt); print(txt); return D, d, th


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=os.environ.get("ECO_OUT", "eco-out")); ap.add_argument("--asof"); ap.add_argument("--no-snapshot", action="store_true"); a = ap.parse_args()
    run(a.out, a.asof, not a.no_snapshot)
