#!/usr/bin/env python3
"""Theme money-flow board. Grok supplies the headlines and the crowd (feed lines filed from its emails); prices and volume show
what money is doing; the board shows where the two agree or disagree, and each state is scored over the next 10 sessions.
  python -m ecosystem.flow file --out DIR --file email.txt --sent "2026-12-30T13:32:00Z" [--checks checks.json]
  python -m ecosystem.flow board --out DIR
Feed lines (copied unchanged):
  T | code | -2..2 | new or old | ALL or tickers | what changed | source     headline or shift for a theme
  C | code | in or out | bull or bear | why                                   crowd attention on X moving to or from a theme
Paper research only. Rows are added once; boards are written once per session and never revised."""
import argparse, json, re, warnings
from pathlib import Path
import numpy as np, pandas as pd
from ecosystem.engine import HERE, expected_session, fetch, nw_sd
warnings.filterwarnings("ignore")
WATCH = [("DEFN", "OILG"), ("CYBR", "DEFN"), ("DRON", "DEFN"), ("CYBR", "DRON"), ("CYBR", "OILG"), ("DRON", "OILG")]   # conflict group
LINK, UP, DOWN, MIN_N, H = .15, np.log(.8 / .01), np.log(.2 / .99), 15, 10
SIGNALS = {"news": "headlines improving, last days count most", "fresh_news": "new facts today only", "news_ahead_of_money": "headlines better than what money has done", "crowd": "X attention moving in", "crowd_without_news": "crowd arriving without news (expected to fail, so scored upside down)", "quiet_buying": "money in while price lags (weak yes on past data)"}
TH = pd.read_csv(HERE / "themes.csv"); CODES = list(TH.code); NAME = dict(zip(TH.code, TH.name)); MEM = {r.code: r.members.split() for r in TH.itertuples()}
rk = lambda x: pd.Series(np.asarray(x, float)).rank(pct=True).values


def session_of(t):
    """The session a message informs: the last close at or after which it could first be used is the board of that day."""
    d = t.tz_localize(None).normalize()
    if t.hour * 60 + t.minute >= 18 * 60 + 15: d += pd.Timedelta(days=1)                         # after the evening board
    while expected_session(pd.Timestamp(d.year, d.month, d.day, 17, tz="America/New_York")) != str(d.date()): d += pd.Timedelta(days=1)
    return str(d.date())


def parse(text):
    c = "|".join(CODES); text = re.sub(rf"(?:^|\s)(?=(?:T\s?\|\s?(?:{c})\s?\||C\s?\|\s?(?:{c})\s?\|))", "\n", text); T, C, bad = [], [], []
    for ln in text.splitlines():
        f = [x.strip(" *`") for x in ln.strip(" >*`\t").split("|")]
        if f[0] not in ("T", "C") or len(f) < 2: continue
        cut = ln.rstrip().endswith(("...", "\u2026"))
        if f[0] == "T" and len(f) in (7, 8) and not cut and f[1] in CODES and re.fullmatch(r"[+-]?[0-2]", f[2]) and f[3].lower() in ("new", "old"): T.append(dict(code=f[1], score=int(f[2]), fresh=f[3].lower(), who=f[4], what="; ".join(f[5:-1]), source=f[-1]))
        elif f[0] == "C" and len(f) == 5 and not cut and f[1] in CODES and f[2].lower() in ("in", "out") and f[3].lower() in ("bull", "bear"): C.append(dict(code=f[1], way=f[2].lower(), mood=f[3].lower(), why=f[4]))
        else: bad.append(ln.strip()[:90])
    return T, C, bad


def add(p, rows):
    if rows: d = pd.DataFrame(rows); (pd.concat([pd.read_csv(p, dtype=str), d]) if p.exists() else d).to_csv(p, index=False)


def file_feed(out, path, sent, checks=None, test=False):
    t = pd.Timestamp(sent).tz_convert("America/New_York"); day = session_of(t); text = Path(path).read_text(); T, C, bad = parse(text); d = out / "flow"; key = t.strftime("%Y-%m-%d %H:%M"); ck = json.loads(Path(checks).read_text()) if checks else {}
    old = pd.read_csv(d / "feeds.csv") if (d / "feeds.csv").exists() else pd.DataFrame(columns=["sent"])
    print(("TEST: nothing was written. " if test else "") + f"sent {key} ET, for the board of {day}: {len(T)} headline rows, {len(C)} crowd rows, {len(bad)} not readable"); [print("  not readable:", b) for b in bad]
    for r in T: r["checked"] = ck.get(r["code"], ""); print(f"  {r['code']} {r['score']:+d} {r['fresh']} [{r['who']}] {r['what']} ({r['source']}){' checked: ' + r['checked'] if r['checked'] else ''}")
    for r in C: print(f"  {r['code']} crowd {r['way']}, {r['mood']}: {r['why']}")
    if test: return
    if key in set(old.sent): print("already filed; not changed"); return
    if (d / "boards" / f"{day}.csv").exists(): print(f"the {day} board is already written; not filed, so it cannot be back-dated"); return
    d.mkdir(exist_ok=True); add(d / "headlines.csv", [dict(day=day, sent=key, **r) for r in T]); add(d / "crowd.csv", [dict(day=day, sent=key, **r) for r in C]); add(d / "feeds.csv", [dict(sent=key, day=day, headlines=len(T), crowd=len(C), bad=len(bad))])


def money(X):
    """Per theme and session: return against the average theme stock, net money, share of all dollar volume, breadth."""
    ix = X["Close"]["SPY"].dropna().index; s = [k for k in sorted({m for v in MEM.values() for m in v}) if k in X["Close"]]; C, V = X["Close"].loc[ix, s].astype(float), X["Volume"].loc[ix, s].astype(float)
    r = np.log(C / C.shift()).clip(-.7, .7); e = r.sub(r.mean(axis=1), axis=0); dv = (C * V).fillna(0); f = lambda g: pd.DataFrame({c: g([m for m in MEM[c] if m in s]) for c in CODES})
    x, D, S = f(lambda m: e[m].mean(axis=1)), f(lambda m: dv[m].sum(axis=1)), f(lambda m: (np.sign(e[m].fillna(0)) * dv[m]).sum(axis=1)); sh = lambda n: D.rolling(n).sum().div(dv.sum(axis=1).rolling(n).sum(), axis=0)
    up = f(lambda m: (C[m] > C[m].rolling(21).mean()).where(C[m].notna()).mean(axis=1))
    return dict(x=x, net=S.rolling(10).sum() / D.rolling(10).sum(), att=np.log(sh(5) / sh(63)), up=up, ix=ix)


CHIPS = ["SEMI", "MEMO", "SEQP", "OPTC", "SERV"]


def chosen(X, days, i):
    """Rules fixed Dec 31, 2026. RED: SMH closes down 1% or more and a theme outside chips is in the day's top 3, up 1% or more, with 75% of
    its stocks up. GAP: SMH opens down 1% or more and the theme's opening gap is in the top 3 and 1.5% or more, on 1.5x its usual dollar volume."""
    if "SMH" not in X["Close"]: return []
    C, O, V = (X[k].loc[X["Close"]["SPY"].dropna().index].astype(float) for k in ("Close", "Open", "Volume")); f = lambda q: pd.Series({c: q.reindex(MEM[c]).mean() for c in CODES})
    r, g, dv = 100 * (C.iloc[i] / C.iloc[i - 1] - 1), 100 * (O.iloc[i] / C.iloc[i - 1] - 1), C * V; R, G, U, W = f(r), f(g), f((r > 0).astype(float).where(r.notna())), f(dv.iloc[i] / dv.iloc[i - 20:i].mean()); w = []
    for c in CODES:
        if c in CHIPS: continue
        if r.SMH <= -1 and R.rank(ascending=False)[c] <= 3 and R[c] >= 1 and U[c] >= .75: w.append(dict(day=days[i], rule="RED", code=c, theme=round(R[c], 2), smh=round(r.SMH, 2)))
        if g.SMH <= -1 and G.rank(ascending=False)[c] <= 3 and G[c] >= 1.5 and W[c] >= 1.5: w.append(dict(day=days[i], rule="GAP", code=c, theme=round(G[c], 2), smh=round(g.SMH, 2)))
    return w


def links(x, i):
    """How closely each pair of themes moves together, against the average theme stock: last 20 sessions against the 60 before.
    A change is only called when it is larger than chance usually gives for one pair (about 1 in 10). Watch only: not a scored signal."""
    a, b = x.iloc[i - 19:i + 1].corr(), x.iloc[i - 79:i - 19].corr(); z = (np.arctanh(a.clip(-.99, .99)) - np.arctanh(b.clip(-.99, .99))) / (1 / 17 + 1 / 57) ** .5
    d = pd.DataFrame([(p, q, a.loc[p, q], b.loc[p, q], z.loc[p, q]) for k, p in enumerate(CODES) for q in CODES[k + 1:]], columns=["a", "b", "now", "before", "z"])
    d["change"] = np.select([d.z >= 1.64, d.z <= -1.64], ["growing", "shrinking"], "steady"); return d


def link_lines(d, b):
    g = {frozenset((r.a, r.b)): r for r in d.itertuples()}; s = lambda r, q: f"{NAME[q]} {r.now:+.2f} (was {r.before:+.2f}, {r.change})"; L = ["", "## Links between themes (last 20 sessions against the 60 before; watch only)", "+1 is moving in step, 0 is unrelated, -1 is opposite. Most small changes are chance.", "", "Conflict group:"]
    L += [f"- {NAME[p]} with {s(g[frozenset((p, q))], q)}" for p, q in WATCH] + ["", "| Theme with money in or news | Moves most closely with | Links that grew | Links that shrank |", "|---|---|---|---|"]
    for c in b[(b.state != "quiet") & (b.state != "LEADER LOSING MONEY")].sort_values("money", ascending=False).code:
        t = [(r, r.b if r.a == c else r.a) for r in d[(d.a == c) | (d.b == c)].itertuples()]; f = lambda q: "; ".join(s(*k) for k in q[:3]) or "none"
        L.append(f"| {NAME[c]} | {f(sorted(t, key=lambda k: -k[0].now))} | {f(sorted([k for k in t if k[0].change == 'growing' and k[0].now >= .3], key=lambda k: -k[0].z))} | {f(sorted([k for k in t if k[0].change == 'shrinking' and k[0].before >= .3], key=lambda k: k[0].z))} |")
    return L


def label(b):
    n, m = b.news, b.money; good, badn = n >= .75, n <= -.75; hi, lo = m >= .65, m <= .35; lead = b.r63_rank >= .8
    return np.select([good & lo & lead, good & hi, good, badn & hi, badn & lo, badn, hi & (b.attention >= .65), lo & lead],
                     ["GOOD NEWS, MONEY LEAVING", "NEWS AND MONEY IN", "NEWS, MONEY NOT IN YET", "BAD NEWS ABSORBED", "BAD NEWS, MONEY OUT", "BAD NEWS, MONEY UNDECIDED", "MONEY IN, NO NEWS FOUND", "LEADER LOSING MONEY"], "quiet")


def decide(x, k):
    noise = .47 * (56 / k) ** .5; sg = max(noise, nw_sd(x, 2 * H)) if len(x) >= 40 else noise; l, st = 0., ("collecting", 0)
    for i, v in enumerate(x, 1):
        l += (v * LINK - LINK ** 2 / 2) / sg ** 2
        if st[1] == 0 and i >= MIN_N and l >= UP: st = ("CONFIRMED", i)
        if st[1] == 0 and i >= MIN_N and l <= DOWN: st = ("TOO WEAK", i)
    return st, l


def ask_text(b, day):
    """The public list Grok opens: where money moved and no reason is known."""
    f = lambda st, up: [f"{r.code} ({r.name_}): money {'coming in' if up else 'leaving'}" for r in b[b.state == st].sort_values("money", ascending=not up).head(4).rename(columns={"name": "name_"}).itertuples()]
    q = f("MONEY IN, NO NEWS FOUND", True) + f("LEADER LOSING MONEY", False)
    return f"Themes where money moved with no known reason, close of {day}:\n" + ("\n".join(q) or "none") + "\n"


def board(out, X=None, day=None):
    d = out / "flow"; (d / "boards").mkdir(parents=True, exist_ok=True); s = ["SPY", "SMH", *sorted({m for v in MEM.values() for m in v})]
    if X is None: n = pd.Timestamp.now(tz="America/New_York"); X = fetch(s, str((n - pd.Timedelta(days=260)).date()), str((n + pd.Timedelta(days=1)).date())); want = expected_session(n)
    else: want = day
    M = money(X); ix = M["ix"]
    if want not in ix.strftime("%Y-%m-%d"): raise SystemExit(f"no {want} prices yet; board not written")
    i = ix.get_loc(pd.Timestamp(want)); x, days = M["x"], list(ix.strftime("%Y-%m-%d")); R = lambda n, j=i: x.iloc[j - n + 1:j + 1].sum()
    rd = lambda n: pd.read_csv(d / n) if (d / n).exists() else None; hd, cr = rd("headlines.csv"), rd("crowd.csv"); age = {q: i - k for k, q in enumerate(days[:i + 1])}
    def tally(t, val, only=None):
        o = pd.Series(0., CODES)
        if t is None: return o
        t = t[t.day.isin(age)].assign(v=val, a=lambda q: q.day.map(age)); t = t[t.a <= 9]
        if "checked" in t: t = t[t.checked.astype(str).str.lower() != "no"]
        if only is not None: t = t[only(t)]
        g = t.groupby(["code", "day", "a"]).v.mean().reset_index(); g["v"] *= .5 ** (g.a / 3)     # one voice per theme and day; half-life 3 sessions
        return o.add(g.groupby("code").v.sum(), fill_value=0).reindex(CODES)
    news = tally(hd, lambda q: q.score.astype(float)); fresh = tally(hd, lambda q: q.score.astype(float), lambda q: (q.a == 0) & (q.fresh == "new")); crowd = tally(cr, lambda q: np.where(q.way == "in", 1., -1.) if len(q) else [])
    b = pd.DataFrame(dict(code=CODES, name=[NAME[c] for c in CODES], news=news.values, fresh=fresh.values, crowd=crowd.values, net=M["net"].iloc[i].values, money=rk(M["net"].iloc[i]), attention=rk(M["att"].iloc[i]), breadth=100 * M["up"].iloc[i].values,
                          r5=100 * R(5).values, r10=100 * R(10).values, r21=100 * R(21).values, r63=100 * R(63).values, r63_rank=rk(R(63))))
    b["state"] = label(b); live = bool((b.news != 0).any() or (b.crowd != 0).any())
    b["s_news"], b["s_fresh_news"], b["s_crowd"] = b.news, b.fresh, b.crowd; b["s_news_ahead_of_money"] = rk(b.news) - b.money; b["s_crowd_without_news"] = -(rk(b.crowd) - rk(b.news)); b["s_quiet_buying"] = b.money - rk(b.r21)
    p = d / "boards" / f"{want}.csv"; prev = sorted(q for q in (d / "boards").glob("*.csv") if q.stem < want)
    if not p.exists(): b.round(4).to_csv(p, index=False)
    else: b = pd.read_csv(p)
    # scoring: next open to the close 10 sessions later (return), and net money over those sessions
    O, C = X["Open"], X["Close"]; sc, ev = [], []
    for q in sorted((d / "boards").glob("*.csv")):
        if q.stem not in days: continue
        j = days.index(q.stem); z = pd.read_csv(q).set_index("code").reindex(CODES)
        for h in (5, H, 20):
            if j + h >= len(ix): continue
            y = np.log(C.loc[ix[j + h]].astype(float) / O.loc[ix[j + 1]].astype(float)); y = pd.Series({c: y.reindex(MEM[c]).mean() for c in CODES}); y = 100 * (y - y.mean()); fm = M["net"].iloc[j + h] if h == H else None
            for k in SIGNALS:
                a = z[f"s_{k}"]
                if a.std() > 0: sc.append((q.stem, h, k, a.rank().corr(y.rank()), a.rank().corr(fm.rank()) if fm is not None else np.nan))
            ev += [(q.stem, h, c, z.state[c], y[c], (fm[c] > 0) if fm is not None else np.nan) for c in CODES]
    sc = pd.DataFrame(sc, columns=["day", "h", "signal", "ret_link", "money_link"]); sc.round(4).to_csv(d / "scores.csv", index=False); ev = pd.DataFrame(ev, columns=["day", "h", "code", "state", "ret", "money_in"])
    L = [f"# Theme money flow · {want}", "", "What Grok reports against what money is doing, across " + f"{len(CODES)} fixed themes. Paper research; the states describe today and are not yet proven to say what comes next.", ""]
    fd = rd("feeds.csv"); fd = fd[fd.day == want] if fd is not None else None; L += [f"Grok feeds in this board: {len(fd)} ({', '.join(x[-5:] for x in fd.sent)} ET)" if fd is not None and len(fd) else "Grok feeds in this board: none. Money read only.", ""]
    if prev:
        o = pd.read_csv(prev[-1]).set_index("code").state; ch = b[(b.state != b.code.map(o)) & (b.state != "quiet")]; L += ["## Changed since the last board", *([f"- {r.name_}: {o.get(r.code)} -> **{r.state}**" for r in ch.rename(columns={"name": "name_"}).itertuples()] or ["- none"]), ""]
    L += ["## Themes that are not quiet", "| Theme | State | News | Crowd | Net money (rank) | Share of volume (rank) | 5 | 10 | 21 | 63 sessions | Latest from Grok |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    od = ["NEWS, MONEY NOT IN YET", "NEWS AND MONEY IN", "MONEY IN, NO NEWS FOUND", "BAD NEWS ABSORBED", "GOOD NEWS, MONEY LEAVING", "LEADER LOSING MONEY", "BAD NEWS, MONEY UNDECIDED", "BAD NEWS, MONEY OUT"]
    for r in b[b.state != "quiet"].assign(o=lambda q: q.state.map(od.index)).sort_values(["o", "money"], ascending=[True, False]).rename(columns={"name": "name_"}).itertuples():
        w = hd[(hd.code == r.code) & hd.day.isin(days[max(0, i - 4):i + 1])].tail(1) if hd is not None else []; w = f"{w.what.iloc[0]} ({w.source.iloc[0]}, {w.day.iloc[0]})" if len(w) else ""
        L.append(f"| {r.name_} | {r.state} | {r.news:+.1f} | {r.crowd:+.1f} | {100 * r.net:+.0f}% ({100 * r.money:.0f}) | {100 * r.attention:.0f} | {r.r5:+.1f}% | {r.r10:+.1f}% | {r.r21:+.1f}% | {r.r63:+.1f}% | {w} |")
    ch_p = d / "chosen.csv"; old = pd.read_csv(ch_p) if ch_p.exists() else pd.DataFrame(columns=["day"])
    if want not in set(old.day.astype(str)): add(ch_p, chosen(X, days, i))
    old = pd.read_csv(ch_p) if ch_p.exists() else pd.DataFrame(columns=["day", "rule", "code", "theme", "smh"]); L += ["", "## Themes chosen while chips fell (logged from Dec 31, 2026; watch only)", "RED: top 3 theme on a day SMH closed down 1% or more. GAP: gapped up on heavy volume while SMH gapped down.", ""]
    L += [f"- {r.day} {r.rule}: {NAME[r.code]} {r.theme:+.1f}%, SMH {r.smh:+.1f}%" for r in old.tail(8).itertuples()] or ["- none yet"]; done = []
    for r in old.itertuples():
        if r.day in days and days.index(r.day) + H < len(ix):
            j = days.index(r.day); y = 100 * (C.loc[ix[j + H]].astype(float) / O.loc[ix[j + 1]].astype(float) - 1); t = pd.Series({c: y.reindex(MEM[c]).mean() for c in CODES}); done.append((r.rule, r.code == "CYBR", t[r.code] - t.mean(), t[r.code] - y.get("SMH", np.nan)))
    if done: z = pd.DataFrame(done, columns=["rule", "cyb", "avg", "smh"]); L += ["", f"After {H} sessions: " + "; ".join(f"{k} {len(q)} cases, {q.avg.mean():+.1f}% against the average theme, {q.smh.mean():+.1f}% against SMH" for k, q in [*z.groupby("rule"), ("Cybersecurity RED", z[z.cyb & (z.rule == "RED")])] if len(q))]
    lk = d / "links" / f"{want}.csv"; lk.parent.mkdir(exist_ok=True); k = links(x, i)
    if not lk.exists(): k.round(3).to_csv(lk, index=False)
    L += link_lines(k, b)
    L += ["", f"## What followed each state ({H} sessions, against the average theme)"]; g = ev[(ev.h == H) & (ev.state != "quiet")]
    L += (["| State | Cases | Return | Money still coming in after |", "|---|---|---|---|"] + [f"| {k} | {len(q)} | {q.ret.mean():+.2f}% | {100 * q.money_in.astype(float).mean():.0f}% |" for k, q in g.groupby("state")]) if len(g) else ["No board is 10 sessions old yet."]
    L += ["", "## Signals (links x100; the test looks for 15)", "| Signal | Meaning | Return: verdict | sessions | link | Money: verdict | link |", "|---|---|---|---|---|---|---|"]
    for k, say in SIGNALS.items():
        q = sc[(sc.signal == k) & (sc.h == H)]; a, c = q.ret_link.dropna().values, q.money_link.dropna().values; (v1, l1), (v2, l2) = decide(a, len(CODES)), decide(c, len(CODES))
        L.append(f"| {k} | {say} | {v1[0]} | {len(a)} | {f'{100 * a.mean():+.0f}' if len(a) else ''} | {v2[0]} | {f'{100 * c.mean():+.0f}' if len(c) else ''} |")
    (out / "ASK.md").write_text(ask_text(b, want))
    t = "\n".join(L) + "\n"; (out / "FLOW.md").write_text(t); print(t); return b


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("do", choices=["file", "board"]); ap.add_argument("--out", required=True); ap.add_argument("--file"); ap.add_argument("--sent"); ap.add_argument("--checks"); ap.add_argument("--test", action="store_true"); a = ap.parse_args()
    file_feed(Path(a.out), a.file, a.sent, a.checks, a.test) if a.do == "file" else board(Path(a.out))
