"""Owner's daily watches (daily bars, after each close).

Ladder for a support/resistance watch, on daily bars since `since`:
  below support      latest close < support (reclaim needed)
  reclaimed          latest close >= support, resistance not tested yet
  resistance tested  a daily high >= resistance; waiting for the pullback
  pullback held      after the test, a down day (close < prior close) whose low stayed >= support - 0.5% and closed
                     >= support, with no close below support since the test  -> the setup the owner asked for
  failed             a close below support after the resistance test
Pullback watch (mode: pullback; support S, zone z%), on daily bars since `since`:
  above zone         no low has come within z% of S yet (waiting for the pullback)
  in zone, holding   a low reached S*(1+z%) or lower and every close stayed >= S
  supported, turned up  after the first zone touch, a green day closing above the prior day's high, closes still >= S
  support broken     a daily close below S
Level watch (mode: level): `close_above` X -> today's daily close above X = "above", else "below" (and whether the high
reached it). Can be combined with `week_close_above`. `manual` notes are echoed (checks the owner does by hand).
Daily RSI(14) (Wilder) is reported with every watch; with `rsi_level`, also above/below that level and any cross today.
With `week_close_above` (+ `week_ending`): the week's close so far vs that level (final on the week's last trading day).
Gap watch (mode: gap, `gap_date` D): P = close before D, O = open on D, gap = O - P.
  holding above open   latest close >= O
  fading               P < latest close < O (reports the share of the gap kept)
  gap filled           any close <= P since D (the gap has faded completely)
With `compare` (list of index ETFs): today's % change vs each, and since `compare_since` (a close date) if given.
With `iv_term: true`: at-the-money implied volatility by expiry from Yahoo option chains (Black-Scholes on the bid/ask
mid, or the last trade when there is no quote; call and put at the strike nearest the close, averaged). Reports the
front month (first standard monthly expiry >= 7 days out; last trades from before today are skipped), ~6 months and ~12 months, the 6m-minus-front spread, and the change in the
6m and 12m IV since the first logged day. Every expiry's ATM IV is appended to iv_term_log.csv (one set per day).
Green-volume check: green days since `since` with volume vs the 20-day average; "expanding" when the latest two green
days rise in volume and the latest is >= 1.0x average.

  python -m revlearn.daily_watch     (writes daily/<date>.md and appends daily_log.csv in the results folder)
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from weekscan import marketdata as md

from .run import out_dir

FILE = Path(__file__).resolve().parent / "daily_watch.yaml"


def rsi(c: pd.Series, n: int = 14) -> pd.Series:
    dlt = c.diff()
    up = dlt.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-dlt.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def grade_pullback(d: pd.DataFrame, s: pd.DataFrame, e: dict) -> tuple[str, str]:
    sup = float(e["support"])
    zone = sup * (1 + float(e.get("zone_pct", 1.5)) / 100)
    broke = s[s["close"] < sup]
    if len(broke):
        return "support broken", f"closed {broke['close'].iloc[0]:.2f} < {sup:g} on {broke.index[0].date()}"
    touch = s[s["low"] <= zone]
    if not len(touch):
        return "above zone", (f"lowest low {s['low'].min():.2f}; zone {sup:g}–{zone:.2f} "
                              f"({(s['close'].iloc[-1] / sup - 1):.1%} above support)")
    t = touch.index[0]
    after = s[s.index > t]
    prev_hi = d["high"].shift(1).reindex(after.index)
    turn = after[(after["close"] > after["open"]) & (after["close"] > prev_hi)]
    if len(turn):
        return "supported, turned up", (f"zone touched {t.date()} (low {s.loc[t, 'low']:.2f}); turned up "
                                        f"{turn.index[0].date()} closing {turn['close'].iloc[0]:.2f}")
    return "in zone, holding", f"zone touched {t.date()} (low {s.loc[t, 'low']:.2f}); closes holding ≥ {sup:g}"


def grade_gap(d: pd.DataFrame, e: dict) -> tuple[str, str]:
    g = pd.Timestamp(e["gap_date"])
    if g not in d.index:
        return "no gap-day bar", f"no bar on {g.date()}"
    i = d.index.get_loc(g)
    p, o = float(e.get("gap_prior_close") or d["close"].iloc[i - 1]), float(d.loc[g, "open"])
    gap = o - p
    after = d[d.index >= g]
    c = float(after["close"].iloc[-1])
    base = (f"gap day {g.date()}: prior close {p:.2f} → open {o:.2f} ({gap / p:+.1%}), "
            f"gap-day high {after['high'].iloc[0]:.2f}, close {after['close'].iloc[0]:.2f}")
    filled = after[after["close"] <= p] if gap > 0 else after[after["close"] >= p]
    if len(filled):
        return "gap filled", f"{base}; closed {filled['close'].iloc[0]:.2f} back through {p:.2f} on {filled.index[0].date()}"
    if (gap > 0 and c >= o) or (gap < 0 and c <= o):
        return "holding above open" if gap > 0 else "holding below open", f"{base}; latest close {c:.2f}"
    kept = (c - p) / gap if gap else float("nan")
    return "fading", f"{base}; latest close {c:.2f} keeps {kept:.0%} of the gap"


def relative(d: pd.DataFrame, e: dict, idx: dict[str, pd.DataFrame]) -> str:
    def chg(x: pd.DataFrame, since=None):
        if since is None:
            return float(x["close"].iloc[-1] / x["close"].iloc[-2] - 1)
        base = x[x.index <= pd.Timestamp(since)]["close"]
        return float(x["close"].iloc[-1] / base.iloc[-1] - 1) if len(base) else float("nan")
    me = chg(d)
    parts = [f"today {e['symbol']} {me:+.2%}"] + [
        f"{k} {chg(idx[k]):+.2%} (rel {100 * (me - chg(idx[k])):+.2f} pp)" for k in e["compare"] if k in idx]
    out = "; ".join(parts)
    if e.get("compare_since"):
        sn = e["compare_since"]
        ms = chg(d, sn)
        out += f" | since {sn} close: {e['symbol']} {ms:+.2%}; " + "; ".join(
            f"{k} {chg(idx[k], sn):+.2%} (rel {100 * (ms - chg(idx[k], sn)):+.2f} pp)" for k in e["compare"] if k in idx)
    return out


def bs_iv(price: float, s: float, k: float, t: float, call: bool, r: float = 0.04) -> float:
    import math
    from scipy.optimize import brentq
    from scipy.stats import norm

    def bs(v):
        d1 = (math.log(s / k) + (r + v * v / 2) * t) / (v * math.sqrt(t))
        d2 = d1 - v * math.sqrt(t)
        return (s * norm.cdf(d1) - k * math.exp(-r * t) * norm.cdf(d2)) if call else \
               (k * math.exp(-r * t) * norm.cdf(-d2) - s * norm.cdf(-d1))
    intrinsic = max(0.0, s - k * math.exp(-r * t)) if call else max(0.0, k * math.exp(-r * t) - s)
    if not price or price <= intrinsic + 1e-6:
        return float("nan")
    try:
        return brentq(lambda v: bs(v) - price, 1e-3, 5.0)
    except ValueError:
        return float("nan")


def iv_term(sym: str, spot: float, asof: pd.Timestamp) -> list[dict]:
    import yfinance as yf
    tk = yf.Ticker(sym)
    rows = []
    for exp in tk.options or []:
        days = (pd.Timestamp(exp) - asof.normalize()).days
        if days < 1:
            continue
        try:
            ch = tk.option_chain(exp)
        except Exception:
            continue
        ivs = []
        for side, call in ((ch.calls, True), (ch.puts, False)):
            if side is None or side.empty:
                continue
            r = side.iloc[(side["strike"] - spot).abs().argsort()[:1]].iloc[0]
            bid, ask, last = (float(r.get(x) or 0) for x in ("bid", "ask", "lastPrice"))
            px, src = ((bid + ask) / 2, "mid") if bid > 0 and ask > 0 else (last, "last")
            ltd = pd.Timestamp(r.get("lastTradeDate")) if r.get("lastTradeDate") is not None else None
            if src == "last" and (ltd is None or ltd.tz_localize(None).normalize() < asof.normalize()):
                continue                       # last trade from before today: priced off an old spot, skip
            v = bs_iv(px, spot, float(r["strike"]), max(days, 1) / 365, call)
            if v == v:
                oi = r.get("openInterest")
                ivs.append((v, src, float(r["strike"]), int(oi) if pd.notna(oi) else 0))
        if ivs:
            rows.append({"symbol": sym, "date": str(asof.date()), "expiry": exp, "days": days,
                         "strike": ivs[0][2], "atm_iv": round(sum(x[0] for x in ivs) / len(ivs), 4),
                         "source": "/".join(x[1] for x in ivs), "oi": sum(x[3] for x in ivs)})
    return rows


def iv_summary(rows: list[dict], hist: pd.DataFrame | None) -> str:
    if not rows:
        return "no option data"
    df = pd.DataFrame(rows)
    monthly = df[(df["days"] >= 7) & pd.to_datetime(df["expiry"]).map(lambda x: x.weekday() in (3, 4) and 15 <= x.day <= 21)]
    front = monthly.iloc[0] if len(monthly) else (df[df["days"] >= 7].iloc[0] if (df["days"] >= 7).any() else df.iloc[0])
    pick = lambda t: df.iloc[(df["days"] - t).abs().argsort()[:1]].iloc[0]
    m6, m12 = pick(182), pick(365)
    txt = (f"ATM IV front {front['atm_iv']:.0%} ({front['expiry']}, {front['days']}d) · "
           f"6m {m6['atm_iv']:.0%} ({m6['expiry']}) · 12m {m12['atm_iv']:.0%} ({m12['expiry']}) · "
           f"6m − front {100 * (m6['atm_iv'] - front['atm_iv']):+.1f} vol pts "
           f"({'backwardation: near-term stress priced' if m6['atm_iv'] < front['atm_iv'] else 'contango: longer-dated premium'})")
    if hist is not None and len(hist):
        first_day = hist["date"].min()
        h0 = hist[hist["date"] == first_day]
        if first_day != rows[0]["date"] and len(h0):
            def near(t):
                return float(h0.iloc[(h0["days"] - t).abs().argsort()[:1]]["atm_iv"].iloc[0])
            d6, d12 = m6["atm_iv"] - near(182), m12["atm_iv"] - near(365)
            txt += (f" · since {first_day}: 6m {100 * d6:+.1f}, 12m {100 * d12:+.1f} vol pts"
                    + (" (6–12m IV rising)" if d6 > 0.02 and d12 > 0.02 else ""))
    return txt


def _div(x: pd.Series, rx: pd.Series, recent: int = 10, back: int = 60, gap: int = 5) -> dict:
    """Latest swing high (pivot: highest within +-3 sessions; the last bar counts if it is the high of the last
    `recent` sessions) vs the previous swing high at least `gap` sessions earlier and within `back` sessions."""
    x = x.dropna()
    piv = list(x.index[(x == x.rolling(7, center=True).max())])
    tail = x.iloc[-recent:].idxmax()
    if x.index.get_loc(tail) >= len(x) - 3:          # forming high in the last 3 sessions (not yet a confirmed pivot)
        piv.append(tail)
    piv = [p for p in dict.fromkeys(piv) if x.index.get_loc(p) >= len(x) - recent - back]
    if not piv or x.index.get_loc(piv[-1]) < len(x) - recent:
        return {"none": True}
    ta = piv[-1]
    prior = [p for p in piv[:-1] if x.index.get_loc(ta) - x.index.get_loc(p) >= gap]
    if not prior:
        return {}
    tb = max(prior, key=lambda p: x[p])
    return {"hh": x[ta] > x[tb], "rsi_lh": rx[ta] < rx[tb], "now": ta, "prev": tb,
            "v_now": float(x[ta]), "v_prev": float(x[tb]), "r_now": float(rx[ta]), "r_prev": float(rx[tb])}


def ratio_watch(d: pd.DataFrame, bench: pd.DataFrame, e: dict) -> tuple[str, str, str]:
    """Stock / benchmark close ratio: trend, RSI(14) of the ratio, and bearish-divergence checks
    (higher high in the last 10 sessions vs the prior 60, with a lower RSI at that high) on the ratio and on price."""
    bn = e.get("ratio_vs", "SPY")
    j = pd.concat([d["close"], bench["close"]], axis=1, join="inner").dropna()
    r = j.iloc[:, 0] / j.iloc[:, 1]
    rr, pr = rsi(r), rsi(d["close"])
    ma20 = r.rolling(20).mean()
    ch = lambda n: float(r.iloc[-1] / r.iloc[-1 - n] - 1)
    dv, dp = _div(r, rr), _div(d["close"], pr)
    above = r.iloc[-1] >= ma20.iloc[-1]
    rdiv = bool(dv.get("hh")) and bool(dv.get("rsi_lh"))
    if rdiv and not above:
        status = f"ratio divergence, breaking down vs {bn}"
    elif rdiv:
        status = f"ratio bearish divergence vs {bn}"
    elif not above:
        status = f"lagging {bn} (ratio < 20d avg)"
    else:
        status = f"leading {bn} (ratio ≥ 20d avg)"
    det = (f"ratio vs {bn} {r.iloc[-1]:.4f}: 1d {ch(1):+.2%}, 5d {ch(5):+.2%}, 20d {ch(20):+.2%}; "
           f"{'above' if above else 'below'} 20d avg {ma20.iloc[-1]:.4f}; ratio RSI {rr.iloc[-1]:.1f}")
    def fmt(lbl, x):
        if not x:
            return f"{lbl}: n/a"
        if x.get("none"):
            return f"{lbl}: no swing high in the last 10 sessions"
        kind = ("higher high, RSI lower high → bearish divergence" if x["hh"] and x["rsi_lh"] else
                "higher high, RSI confirming" if x["hh"] else "no new high")
        return (f"{lbl}: high {x['v_now']:.4g} ({x['now'].date()}, RSI {x['r_now']:.1f}) vs prior "
                f"{x['v_prev']:.4g} ({x['prev'].date()}, RSI {x['r_prev']:.1f}): {kind}")
    extra = fmt("ratio", dv) + "; " + fmt("price", dp)
    return status, det, extra


def curve_10y2y() -> pd.Series:
    """FRED T10Y2Y (10-year minus 2-year Treasury, percent; daily, about one business day behind)."""
    import io
    import urllib.request
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y2Y"
    with urllib.request.urlopen(url, timeout=30) as f:
        t = pd.read_csv(io.StringIO(f.read().decode()))
    t.columns = ["date", "v"]
    t["v"] = pd.to_numeric(t["v"], errors="coerce")
    return t.dropna().set_index(pd.to_datetime(t.dropna()["date"]))["v"]


def fin_gate(kre: pd.DataFrame, spy: pd.DataFrame, e: dict) -> tuple[str, str, str]:
    """Owner's Dec 29 hold on financials: lifted only when KRE/SPY strengthens (KRE green on a SPY red day) and the
    yield curve (10y-2y) stops flattening (5-day change >= 0 and spread >= its 10-day average)."""
    j = pd.concat([kre[["open", "close"]], spy[["open", "close"]]], axis=1, join="inner", keys=["k", "s"]).dropna()
    since = pd.Timestamp(e.get("since"))
    kg = j[("k", "close")] > j[("k", "open")]
    sr = j[("s", "close")] < j[("s", "close")].shift(1)        # SPY red = down day vs the prior close
    hit = j.index[(kg & sr) & (j.index >= since)]
    today = bool(kg.iloc[-1] and sr.iloc[-1])
    r = j[("k", "close")] / j[("s", "close")]
    ma20 = r.rolling(20).mean()
    k1 = float(j[("k", "close")].iloc[-1] / j[("k", "close")].iloc[-2] - 1)
    s1 = float(j[("s", "close")].iloc[-1] / j[("s", "close")].iloc[-2] - 1)
    kre_ok = today or len(hit) > 0
    try:
        c = curve_10y2y()
        c5, c20 = float(c.iloc[-1] - c.iloc[-6]), float(c.iloc[-1] - c.iloc[-21])
        ma10 = float(c.iloc[-10:].mean())
        flat_stop = c5 >= 0 and c.iloc[-1] >= ma10
        ctxt = (f"10y-2y {c.iloc[-1]:.2f}% ({c.index[-1].date()}): 5d {100 * c5:+.0f} bp, 20d {100 * c20:+.0f} bp, "
                f"10d avg {ma10:.2f}% → {'stopped flattening' if flat_stop else 'still flattening' if c5 < 0 else 'mixed (not above 10d avg)'}")
    except Exception as x:  # noqa: BLE001
        flat_stop, ctxt = False, f"yield curve unavailable ({x})"
    status = ("HOLD LIFTED: both conditions met" if (kre_ok and flat_stop) else
              "hold: KRE condition met, curve still flattening" if kre_ok else
              "hold: curve stopped flattening, KRE condition not met" if flat_stop else "hold")
    det = (f"KRE {k1:+.2%} ({'green' if kg.iloc[-1] else 'red'}) vs SPY {s1:+.2%}"
           f"{' — green on a SPY red day ✓' if today else ''}; KRE/SPY {r.iloc[-1]:.4f} "
           f"({'above' if r.iloc[-1] >= ma20.iloc[-1] else 'below'} 20d avg {ma20.iloc[-1]:.4f})")
    extra = (f"KRE green on SPY red days since {since.date()}: "
             f"{', '.join(str(x.date()) for x in hit) or 'none'}; {ctxt}")
    return status, det, extra


def selling_easing(d: pd.DataFrame) -> tuple[str, str]:
    """Is selling easing / are buyers defending? Last 5 sessions vs the 5 before, plus today's candle."""
    x = d.tail(30).copy()
    x["red"] = x["close"] < x["open"]
    x["rng"] = (x["high"] - x["low"]) / x["close"]
    x["cl"] = ((x["close"] - x["low"]) / (x["high"] - x["low"]).replace(0, np.nan)).fillna(0.5)
    v20 = d["volume"].rolling(20).mean()
    a, b = x.iloc[-5:], x.iloc[-10:-5]
    rv_a = (a["volume"][a["red"]] / v20.reindex(a.index)[a["red"]]).mean()
    rv_b = (b["volume"][b["red"]] / v20.reindex(b.index)[b["red"]]).mean()
    hi20 = d["close"].tail(20).max()
    dd = float(d["close"].iloc[-1] / hi20 - 1)
    low10_prior = float(d["low"].iloc[-11:-1].min())
    t = d.iloc[-1]
    tv = float(t["volume"] / v20.iloc[-1])
    tcl = float((t["close"] - t["low"]) / (t["high"] - t["low"])) if t["high"] > t["low"] else 0.5
    new_lows = int(sum(d["close"].iloc[-k] <= d["close"].iloc[-k - 10:-k].min() for k in range(1, 6)))
    checks = {
        "red-day volume falling": bool(rv_a == rv_a and rv_b == rv_b and rv_a < 0.85 * rv_b) or (rv_a != rv_a),
        "ranges contracting": float(a["rng"].mean()) < 0.85 * float(b["rng"].mean()),
        "closing off the lows": float(a["cl"].mean()) >= 0.5,
        "no new 10-day closing low in 3 sessions": all(d["close"].iloc[-k] > d["close"].iloc[-k - 10:-k].min() for k in (1, 2, 3)),
    }
    spring = bool(t["low"] < low10_prior and t["close"] > low10_prior and tcl >= 0.6)
    defend = bool(t["close"] > t["open"] and tcl >= 0.6 and tv >= 1.0 and (t["low"] <= low10_prior * 1.01))
    n = sum(checks.values())
    status = ("BUYERS DEFENDING (green, top of range, ≥ avg volume at the 10-day low)" if defend else
              "spring: undercut the 10-day low and closed back above" if spring else
              f"selling easing ({n}/4)" if n >= 3 else f"selling active ({n}/4 easing signs)")
    det = (f"{dd:+.1%} from the 20-day high close {hi20:.2f}; red-day volume last 5 "
           f"{'none' if rv_a != rv_a else f'{rv_a:.2f}×'} vs prior 5 {'none' if rv_b != rv_b else f'{rv_b:.2f}×'}; "
           f"avg range {a['rng'].mean():.1%} vs {b['rng'].mean():.1%}; avg close location {a['cl'].mean():.2f}; "
           f"new 10-day closing lows in last 5 sessions: {new_lows}; prior 10-day low {low10_prior:.2f}; today "
           f"{'green' if t['close'] > t['open'] else 'red'}, close location {tcl:.2f}, {tv:.2f}× volume · "
           + ", ".join(f"{k} {'✓' if v else '✗'}" for k, v in checks.items()))
    return status, det


def strength_vs(d: pd.DataFrame, benches: list[str], daily: dict) -> str:
    """Incremental strength flags vs each benchmark: today, 5 days, and the ratio vs its 20-day average."""
    parts, beat1, beat5 = [], [], []
    for b in benches:
        if b not in daily:
            continue
        j = pd.concat([d["close"], daily[b]["close"]], axis=1, join="inner").dropna()
        a1 = j.iloc[-1, 0] / j.iloc[-2, 0] - j.iloc[-1, 1] / j.iloc[-2, 1]
        a5 = j.iloc[-1, 0] / j.iloc[-6, 0] - j.iloc[-1, 1] / j.iloc[-6, 1]
        r = j.iloc[:, 0] / j.iloc[:, 1]
        up = r.iloc[-1] >= r.rolling(20, min_periods=10).mean().iloc[-1]
        beat1.append(a1 > 0)
        beat5.append(a5 > 0)
        parts.append(f"vs {b}: today {100 * a1:+.2f} pp, 5d {100 * a5:+.2f} pp, ratio {'above' if up else 'below'} 20d avg")
    flag = ("LEADING both today and over 5 days" if all(beat1) and all(beat5) else
            "leading both today" if all(beat1) else "leading both over 5 days" if all(beat5) else
            "beating one of " + "/".join(benches) + " today" if any(beat1) else "lagging")
    return f"{flag} · " + "; ".join(parts)


def grade(d: pd.DataFrame, e: dict) -> dict:
    avg = d["volume"].shift(1).rolling(20, min_periods=10).mean()
    s = d[d.index >= pd.Timestamp(e["since"])]
    sup, res = float(e.get("support", "nan")), float(e.get("resistance", "nan"))
    out = {"symbol": e["symbol"], "date": str(d.index[-1].date()), "close": float(d["close"].iloc[-1])}
    if s.empty:
        return {**out, "status": "no bars since start", "detail": ""}
    c, lo, hi = s["close"], s["low"], s["high"]
    tests = s.index[hi >= res] if e.get("mode", "sr") == "sr" else []
    if e.get("mode") == "level":
        if e.get("close_above") is not None:
            lv = float(e["close_above"])
            cl, hi_ = float(d["close"].iloc[-1]), float(d["high"].iloc[-1])
            status = f"close above {lv:g}" if cl > lv else f"close below {lv:g}"
            det = (f"close {cl:.2f} vs {lv:g} ({cl / lv - 1:+.1%}); high {hi_:.2f}"
                   + (" reached it intraday" if hi_ >= lv and cl <= lv else ""))
        else:
            status, det = "weekly level watch", f"close {d['close'].iloc[-1]:.2f}"
    elif e.get("mode") == "pullback":
        status, det = grade_pullback(d, s, e)
    elif e.get("mode") == "gap":
        status, det = grade_gap(d, e)
    elif e.get("mode") in ("ratio", "fin_gate"):
        status, det = "ratio watch", ""
    elif len(tests):
        t = tests[0]
        after = s[s.index > t]
        broke = after[after["close"] < sup]
        prev = s["close"].shift(1)
        pulls = after[(after["close"] < prev.reindex(after.index)) & (after["low"] >= sup * 0.995) & (after["close"] >= sup)]
        if len(broke):
            status, det = "failed", f"tested {res:g} on {t.date()}, then closed {broke['close'].iloc[0]:.2f} < {sup:g} on {broke.index[0].date()}"
        elif len(pulls):
            p = pulls.index[0]
            status, det = "pullback held", f"tested {res:g} on {t.date()} (high {hi[t]:.2f}); pullback {p.date()} low {lo[p]:.2f} held {sup:g}, close {c[p]:.2f}"
        else:
            status, det = "resistance tested", f"high {hi[t]:.2f} on {t.date()}; waiting for a pullback that holds {sup:g}"
    elif c.iloc[-1] >= sup:
        status, det = "reclaimed", f"close {c.iloc[-1]:.2f} ≥ {sup:g}; best high {hi.max():.2f}, needs {res:g}"
    else:
        status, det = "below support", f"close {c.iloc[-1]:.2f} < {sup:g}; best high {hi.max():.2f}"
    r_ser = rsi(d["close"])
    if e.get("rsi_level") is not None:
        lv, now_, prev = float(e["rsi_level"]), float(r_ser.iloc[-1]), float(r_ser.iloc[-2])
        cross = " (crossed up today)" if prev < lv <= now_ else " (crossed down today)" if prev >= lv > now_ else ""
        out["rsi_vs_level"] = f"{now_:.1f} {'above' if now_ >= lv else 'below'} {lv:g}{cross}"
    if e.get("green_vol_above") is not None or e.get("close_vs") is not None:
        o_, c_, v_ = (float(d[k].iloc[-1]) for k in ("open", "close", "volume"))
        bits = []
        if e.get("green_vol_above") is not None:
            nv = float(e["green_vol_above"])
            green = c_ > o_
            bits.append(f"{'green' if green else 'red'} day, volume {v_ / 1e6:.2f}M vs {nv / 1e6:.2f}M: "
                        + ("PASS (green, volume above)" if green and v_ > nv else
                           "volume above, but not green" if v_ > nv else
                           "green, but volume short" if green else "FAIL (red, volume short)"))
        if e.get("close_vs") is not None:
            lv = float(e["close_vs"])
            bits.append(f"close {c_:.2f} {'>' if c_ > lv else '≤'} {lv:g} ({c_ / lv - 1:+.2%})")
        out["vol_check"] = "; ".join(bits)
    if e.get("week_close_above") is not None:
        lv = float(e["week_close_above"])
        last = d.index[-1]
        wk_start = last - pd.Timedelta(days=last.weekday())
        end = pd.Timestamp(e.get("week_ending", str((wk_start + pd.Timedelta(days=4)).date())))
        if e.get("week_ending") and last > end + pd.Timedelta(days=3):
            wk_start = end - pd.Timedelta(days=end.weekday())      # graded week is over: keep reporting that week
        wk = d[(d.index >= wk_start) & (d.index <= wk_start + pd.Timedelta(days=6))]
        final = last >= end
        out["week_close"] = (f"week of {wk_start.date()}: {'final' if final else 'so far'} close {wk['close'].iloc[-1]:.2f} "
                             f"{'>' if wk['close'].iloc[-1] > lv else '≤'} {lv:g} "
                             f"({'PASS' if wk['close'].iloc[-1] > lv else 'FAIL'}{'' if final else ', provisional'}); "
                             f"week open {wk['open'].iloc[0]:.2f}")
    if e.get("ifi_weekly"):
        from datetime import datetime, timedelta, timezone
        from weekscan.marketdata import weekly
        from .watchlist import ifi_flags
        last = d.index[-1]
        fri = last + timedelta(days=(4 - last.weekday()) % 7)
        incl = datetime.combine((fri + timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
        f = ifi_flags(weekly(d, incl))
        out["ifi_weekly"] = f"week ending {fri.date()}{'' if last.weekday() >= 3 and last >= fri - timedelta(days=1) else ' (forming)'}: {f['ifi']}"
    g = s[s["close"] > s["open"]]
    vr = (g["volume"] / avg.reindex(g.index)).round(2)
    expanding = len(g) >= 2 and g["volume"].iloc[-1] > g["volume"].iloc[-2] and vr.iloc[-1] >= 1.0
    if e.get("manual"):
        out["manual"] = e["manual"]
    out.update(status=status, detail=det, green_days=len(g),
               green_vol=", ".join(f"{t.date():%m-%d} {v:.2f}×" for t, v in vr.items()),
               expanding_green_vol=bool(expanding), rsi=round(float(rsi(d["close"]).iloc[-1]), 1),
               today=("green" if d["close"].iloc[-1] > d["open"].iloc[-1] else "red")
               + f" {d['open'].iloc[-1]:.2f}→{d['close'].iloc[-1]:.2f}, H {d['high'].iloc[-1]:.2f} L {d['low'].iloc[-1]:.2f}, "
               + f"vol {d['volume'].iloc[-1] / avg.iloc[-1]:.2f}× avg")
    return out


def main() -> int:
    watches = yaml.safe_load(FILE.read_text()) or []
    import time
    syms = sorted({e["symbol"] for e in watches} | {k for e in watches for k in e.get("compare", [])}
                  | {k for e in watches for k in e.get("strength_vs", [])}
                  | {e.get("ratio_vs", "SPY") for e in watches if e.get("mode") in ("ratio", "fin_gate")})
    daily, missing = md.daily(syms, "3y")
    for attempt in range(3):                      # yfinance's cache can lock under threads; retry one by one
        if not missing:
            break
        time.sleep(5)
        for t in list(missing):
            got, _ = md.daily([t], "3y")
            daily.update(got)
        missing = [t for t in missing if t not in daily]
    rows = [grade(daily[e["symbol"]], e) if e["symbol"] in daily else {"symbol": e["symbol"], "status": "no data"}
            for e in watches]
    out = out_dir(None)
    gaps = []
    if daily:
        ref = max(daily.values(), key=len)
        last = ref.index[-1]
        bdays = pd.bdate_range(last - pd.Timedelta(days=10), last)
        hol = {pd.Timestamp("2026-12-25"), pd.Timestamp("2027-01-01")}
        gaps = [str(x.date()) for x in bdays if x not in ref.index and x not in hol]
    ivf = out / "iv_term_log.csv"
    ivh = pd.read_csv(ivf) if ivf.exists() else pd.DataFrame(columns=["symbol", "date", "days", "atm_iv"])
    for e, r in zip(watches, rows):
        bn = e.get("ratio_vs", "SPY")
        if e.get("mode") == "ratio" and e["symbol"] in daily and bn in daily:
            try:
                r["status"], r["detail"], r["ratio_peaks"] = ratio_watch(daily[e["symbol"]], daily[bn], e)
            except Exception as x:
                r["status"], r["detail"] = "ratio failed", str(x)
        if e.get("mode") == "fin_gate" and e["symbol"] in daily and bn in daily:
            try:
                r["status"], r["detail"], r["ratio_peaks"] = fin_gate(daily[e["symbol"]], daily[bn], e)
            except Exception as x:  # noqa: BLE001
                r["status"], r["detail"] = "gate failed", str(x)
        if e.get("selling_easing") and e["symbol"] in daily:
            try:
                st, dt = selling_easing(daily[e["symbol"]])
                r["easing"] = f"{st} — {dt}"
            except Exception as x:  # noqa: BLE001
                r["easing"] = f"failed: {x}"
        if e.get("strength_vs") and e["symbol"] in daily:
            try:
                r["strength"] = strength_vs(daily[e["symbol"]], e["strength_vs"], daily)
            except Exception as x:  # noqa: BLE001
                r["strength"] = f"failed: {x}"
        if e.get("compare") and e["symbol"] in daily:
            try:
                r["relative"] = relative(daily[e["symbol"]], e, daily)
            except Exception as x:
                r["relative"] = f"relative failed: {x}"
        if e.get("iv_term") and e["symbol"] in daily:
            try:
                ivr = iv_term(e["symbol"], r["close"], pd.Timestamp(r["date"]))
                hist = ivh[(ivh["symbol"] == e["symbol"]) & (ivh["date"] != r["date"])]
                r["iv_term"] = iv_summary(ivr, hist)
                ivh = pd.concat([ivh[~((ivh["symbol"] == e["symbol"]) & (ivh["date"] == r["date"]))],
                                 pd.DataFrame(ivr)], ignore_index=True)
            except Exception as x:
                r["iv_term"] = f"option data failed: {x}"
    if len(ivh):
        ivh.to_csv(ivf, index=False)
    day = max((r.get("date", "") for r in rows), default="none")
    (out / "daily").mkdir(parents=True, exist_ok=True)
    L = [f"# Daily watch · {day}", "",
         "| stock | close | status | detail | today | RSI(14) | green-day volume (vs 20-day avg) | expanding |",
         "|---|---|---|---|---|---|---|---|"]
    extra = [f"- **{r['symbol']}**: " + "; ".join(x for x in (r.get("rsi_vs_level") and f"RSI {r['rsi_vs_level']}",
                                                             r.get("week_close"),
                                                             r.get("ifi_weekly") and f"IFI {r['ifi_weekly']}",
                                                             r.get("relative") and f"vs indexes: {r['relative']}",
                                                             r.get("vol_check") and f"today vs owner's levels: {r['vol_check']}",
                                                             r.get("easing") and f"selling / bottoming: {r['easing']}",
                                                             r.get("strength") and f"theme strength: {r['strength']}",
                                                             r.get("ratio_peaks") and f"{'financials hold' if r['symbol'] == 'KRE' else 'divergence check'}: {r['ratio_peaks']}",
                                                             r.get("iv_term") and f"options term structure: {r['iv_term']}",
                                                             r.get("manual") and f"manual check: {r['manual']}") if x)
             for r in rows if any(r.get(k) for k in ("rsi_vs_level", "week_close", "ifi_weekly", "relative", "vol_check", "easing", "strength", "ratio_peaks", "iv_term", "manual"))]
    for r in rows:
        L.append(f"| {r['symbol']} | {r.get('close', float('nan')):.2f} | **{r['status']}** | {r.get('detail', '')} | "
                 f"{r.get('today', '')} | {r.get('rsi', '')} | {r.get('green_vol', '')} | {'yes' if r.get('expanding_green_vol') else 'no'} |")
    if extra:
        L += [""] + extra
    if gaps:
        L += ["", f"> **Data warning:** Yahoo's daily bars are missing {', '.join(gaps)}. 'Today' changes and "
              "prior-close references span more than one session; levels and closes are unaffected."]
    (out / "daily" / f"{day}.md").write_text("\n".join(L) + "\n")
    f = out / "daily_log.csv"
    new = not f.exists()
    with f.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["date", "symbol", "close", "status", "detail", "today", "green_vol",
                                           "expanding_green_vol", "green_days", "rsi", "rsi_vs_level", "week_close", "ifi_weekly",
                                           "relative", "vol_check", "easing", "strength", "ratio_peaks", "iv_term"],
                           extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerows(rows)
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
