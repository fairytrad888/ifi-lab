"""Owner's watchlist: weekly status of each name's next check box (weekly bars, completed weeks only).

w_defend (buyers defending with a W / double bottom and a higher low), a status ladder on bars since `start`:
  invalidated        the latest weekly close is below the stop
  new low            the lowest low of the window is this week: no W yet
  no bounce          since the low (L1), no high has reached L1 + 1 weekly ATR
  bounce             a bounce to a middle peak P (>= 1 ATR above L1), but no pullback of >= 0.5 ATR from P yet
  higher low forming a pullback from P whose low (L2) stays above L1; not yet turned up
  higher low confirmed  after L2, a weekly close above the high of the L2 week
  W complete         after the higher low, a weekly close above P: buyers defended (the check box)
defending_bar: green week, close in the top 40% of its range, volume above its 20-week average (latest week, and the
  count since the window start).
confirm_week: on the week ending `confirm_by`, a green weekly close (close > open) above the prior week's close and
  above the stop = confirmed ("strong" if it also closes above the prior week's high); before that week: pending.
monthly_green: the month's close above its open with volume >= monthly_min_volume (last completed month and month to date).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from weekscan.marketdata import weekly

FILE = Path(__file__).resolve().parent / "watchlist.yaml"


def load() -> list[dict]:
    return yaml.safe_load(FILE.read_text()) or [] if FILE.exists() else []


def _atr(w: pd.DataFrame, n: int = 14) -> pd.Series:
    pc = w["close"].shift(1)
    tr = pd.concat([w["high"] - w["low"], (w["high"] - pc).abs(), (w["low"] - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=4).mean()


def w_status(w: pd.DataFrame, start: pd.Timestamp, stop: float) -> dict:
    """W ladder on weekly bars from `start` (w: full weekly history, used for ATR)."""
    atr = float(_atr(w).iloc[-1])
    s = w[w.index >= start]
    if s.empty:
        return {"w": "no data since window start"}
    lo, hi, cl = s["low"].to_numpy(), s["high"].to_numpy(), s["close"].to_numpy()
    n = len(s)
    i1 = int(np.argmin(lo))
    L1 = float(lo[i1])
    out = {"L1": L1, "L1_week": str(s.index[i1].date()), "atr": atr}
    if cl[-1] < stop:
        return {**out, "w": "invalidated", "detail": f"weekly close {cl[-1]:.2f} below the stop {stop:.2f}"}
    if i1 == n - 1:
        return {**out, "w": "new low", "detail": f"lowest low of the window this week ({L1:.2f})"}
    P, iP, i2, L2, done = -np.inf, None, None, np.inf, None
    for k in range(i1 + 1, n):
        if i2 is None:
            if hi[k] > P:
                P, iP = float(hi[k]), k
            elif P - L1 >= atr and P - lo[k] >= 0.5 * atr:
                i2, L2 = k, float(lo[k])
        else:
            if cl[k] > P:
                done = k
                break
            if lo[k] < L2:
                i2, L2 = k, float(lo[k])
    if i2 is None:
        if P - L1 < atr:
            return {**out, "w": "no bounce", "detail": f"best bounce {P:.2f}, needs {L1 + atr:.2f} (L1 + 1 ATR)"}
        return {**out, "w": "bounce", "P": P, "P_week": str(s.index[iP].date()),
                "detail": f"peak {P:.2f}; no pullback of 0.5 ATR yet (a dip to {P - 0.5 * atr:.2f} starts the second leg)"}
    out.update(P=P, P_week=str(s.index[iP].date()), L2=L2, L2_week=str(s.index[i2].date()))
    if L2 <= L1:
        return {**out, "w": "new low", "detail": f"pullback undercut L1 ({L2:.2f} <= {L1:.2f})"}
    if done is not None:
        return {**out, "w": "W complete",
                "detail": f"closed {cl[done]:.2f} above the middle peak {P:.2f} in week {s.index[done].date()}; "
                          f"higher low {L2:.2f} vs {L1:.2f}"}
    turned = [k for k in range(i2 + 1, n) if cl[k] > hi[i2]]
    if not turned:
        return {**out, "w": "higher low forming",
                "detail": f"L1 {L1:.2f} → peak {P:.2f} → L2 {L2:.2f} (+{(L2 / L1 - 1):.1%}); "
                          f"turn-up needs a close above {hi[i2]:.2f}"}
    return {**out, "w": "higher low confirmed",
            "detail": f"L2 {L2:.2f} > L1 {L1:.2f}, turned up; W completes on a close above {P:.2f}"}


def defending_bar(w: pd.DataFrame, start: pd.Timestamp) -> dict:
    o, h, l, c, v = (w[k] for k in ("open", "high", "low", "close", "volume"))
    avg = v.shift(1).rolling(20, min_periods=4).mean()
    loc = (c - l) / (h - l).replace(0, np.nan)
    ok = (c > o) & (loc >= 0.6) & (v > avg)
    since = ok[ok.index >= start]
    last = w.index[-1]
    return {"bar_this_week": bool(ok.iloc[-1]), "bars_since_start": int(since.sum()),
            "last_bar_week": str(since[since].index[-1].date()) if since.any() else "",
            "vol_vs_avg": float(v.iloc[-1] / avg.iloc[-1]) if avg.iloc[-1] == avg.iloc[-1] else np.nan,
            "green": bool(c.iloc[-1] > o.iloc[-1]), "week": str(last.date())}


def confirm_week(w: pd.DataFrame, by: pd.Timestamp, stop: float, min_vol_ratio: float | None = None,
                 min_volume: float | None = None, above: float | None = None, vs_prior: bool = True) -> dict:
    by = pd.Timestamp(by)
    if w.index[-1] < by:
        return {"confirm": "pending", "confirm_detail": f"graded on the week ending {by.date()}"}
    if by not in w.index:
        return {"confirm": "no bar", "confirm_detail": f"no weekly bar for {by.date()}"}
    k = w.index.get_loc(by)
    o, h, c = w["open"].iloc[k], w["high"].iloc[k - 1], w["close"].iloc[k]
    pc = w["close"].iloc[k - 1]
    avg = w["volume"].shift(1).rolling(20, min_periods=4).mean().iloc[k]
    vr = float(w["volume"].iloc[k] / avg) if avg == avg and avg > 0 else float("nan")
    vol_ok = min_vol_ratio is None or (vr == vr and vr >= min_vol_ratio)
    vabs = float(w["volume"].iloc[k])
    vol_ok = vol_ok and (min_volume is None or vabs >= min_volume)
    lvl_ok = above is None or c > above
    ok = c > o and (c > pc or not vs_prior) and c >= stop and vol_ok and lvl_ok
    strong = ok and c > h
    return {"confirm": "confirmed (strong)" if strong else "confirmed" if ok else "not confirmed",
            "confirm_detail": f"week {by.date()}: {o:.2f} → {c:.2f} ({'green' if c > o else 'red'}), prior close {pc:.2f}, "
                              f"prior high {h:.2f}, volume {vr:.1f}× avg"
                              + (f" (needs ≥ {min_vol_ratio:g}×)" if min_vol_ratio is not None else "")
                              + (f", {vabs / 1e6:.2f}M shares (needs ≥ {min_volume / 1e6:g}M)" if min_volume else "")
                              + (f", level {above:g} {'cleared' if lvl_ok else 'not cleared'}" if above else "")}


def monthly_green(daily: pd.DataFrame, min_vol: float, now) -> dict:
    d = daily[daily.index < pd.Timestamp(now.date())]
    m = d.resample("ME").agg({"open": "first", "close": "last", "volume": "sum"}).dropna()
    cur = pd.Timestamp(now.date()).to_period("M")
    done = m[m.index.to_period("M") < cur]
    mtd = m[m.index.to_period("M") == cur]
    out = {}
    if len(done):
        r = done.iloc[-1]
        out["last_month"] = str(done.index[-1].to_period("M"))
        out["last_month_met"] = bool(r["close"] > r["open"] and r["volume"] >= min_vol)
        out["last_month_detail"] = (f"{'green' if r['close'] > r['open'] else 'red'} "
                                    f"({r['open']:.2f} → {r['close']:.2f}), volume {r['volume'] / 1e6:.2f}M")
    if len(mtd):
        r = mtd.iloc[-1]
        out["mtd_detail"] = (f"{'green' if r['close'] > r['open'] else 'red'} so far "
                             f"({r['open']:.2f} → {r['close']:.2f}), volume {r['volume'] / 1e6:.2f}M of "
                             f"{min_vol / 1e6:.1f}M")
    return out


def ifi_flags(w: pd.DataFrame) -> dict:
    """IFI weekly flags on the latest completed week and how many weeks since each last printed."""
    from weekscan import scan
    x = scan.read_weekly(w)
    if x is None:
        return {"ifi": "not enough history"}
    cols = {"red bar": "ad_washout", "green bar": "ad_washout_exit", "Sig△": "sig_trig_bull", "Matrix▲": "mx_strong_bull",
            "A&D▲": "ad_bull_div"}
    now_ = [k for k, c in cols.items() if c in x and bool(x[c].iloc[-1])]
    ago = []
    for k, c in cols.items():
        if c in x:
            hits = [i for i in range(1, 9) if bool(x[c].iloc[-1 - i])]
            if hits:
                ago.append(f"{k} {hits[0]}w ago")
    acc = bool(x["ad_washout"].iloc[-1]) or bool(x["ad_washout_exit"].iloc[-1])
    return {"ifi": ("this week: " + (", ".join(now_) or "none")) + ("; recent: " + ", ".join(ago) if ago else ""),
            "ifi_accumulation_this_week": acc}


def check(daily: dict, now) -> list[dict]:
    rows = []
    for e in load():
        s = e["symbol"]
        r = {"symbol": s, "stop": e["stop"], "note": e.get("note", ""), "checks": e["checks"]}
        if s not in daily:
            rows.append({**r, "w": "no data"})
            continue
        d = daily[s]
        if e.get("data_from"):
            d = d[d.index >= pd.Timestamp(e["data_from"])]
        w = weekly(d, now)
        if w.empty:
            rows.append({**r, "w": "no data"})
            continue
        start = pd.Timestamp(e.get("start") or pd.Timestamp(e["flag_week"]) - pd.Timedelta(weeks=3))
        r.update(week=str(w.index[-1].date()), close=float(w["close"].iloc[-1]))
        if "w_defend" in e["checks"]:
            r.update(w_status(w, start, e["stop"]))
        elif float(w["close"].iloc[-1]) < e["stop"]:
            r.update(w="invalidated", detail=f"weekly close {w['close'].iloc[-1]:.2f} below the stop {e['stop']:.2f}")
        if "defending_bar" in e["checks"] or "w_defend" in e["checks"]:
            r.update(defending_bar(w, start))
        if "confirm_week" in e["checks"]:
            r.update(confirm_week(w, e["confirm_by"], e["stop"], e.get("confirm_min_vol_ratio"),
                                  e.get("confirm_min_volume"), e.get("confirm_above"),
                                  e.get("confirm_vs_prior", True)))
        if "ifi_flags" in e["checks"]:
            r.update(ifi_flags(w))
        if "monthly_green" in e["checks"]:
            r.update(monthly_green(d, e.get("monthly_min_volume", 0), now))
        rows.append(r)
    return rows


def report(rows: list[dict]) -> list[str]:
    if not rows:
        return []
    L = ["", "## Watchlist: next check box", "",
         "| stock | close | stop | W (buyers defending) | defending bar | confirmation / monthly | note |",
         "|---|---|---|---|---|---|---|"]
    for r in rows:
        w = f"**{r['w']}**: {r.get('detail', '')}" if "w_defend" in r["checks"] or r.get("w") == "invalidated" else ""
        db = ""
        if "bar_this_week" in r:
            db = (("**yes this week**" if r["bar_this_week"] else "not this week")
                  + f" (vol {r['vol_vs_avg']:.1f}× avg; {r['bars_since_start']} since window start"
                  + (f", last {r['last_bar_week']}" if r["last_bar_week"] else "") + ")")
        mo = ""
        if "monthly_green" in r["checks"]:
            mo = "; ".join(x for x in (
                (f"{r['last_month']}: {'**met**' if r['last_month_met'] else 'not met'}, {r['last_month_detail']}"
                 if "last_month" in r else ""), (f"month to date: {r['mtd_detail']}" if "mtd_detail" in r else "")) if x)
        if "confirm" in r:
            mo = f"**{r['confirm']}**: {r['confirm_detail']}" + (f"; {mo}" if mo else "")
        if "ifi" in r:
            mo = f"IFI {r['ifi']}" + (f"; {mo}" if mo else "")
        L.append(f"| {r['symbol']} | {r.get('close', float('nan')):.2f} | {r['stop']:.2f} | {w} | {db} | {mo} | "
                 f"{r['note']} |")
    return L


def push_lines(rows: list[dict]) -> list[str]:
    out = []
    for r in rows:
        bits = []
        if "w_defend" in r["checks"] or r.get("w") == "invalidated":
            bits.append(f"W: {r['w']}")
        if r.get("bar_this_week"):
            bits.append("defending bar this week")
        if "confirm" in r:
            bits.append(f"confirmation {r['confirm']}")
        if r.get("ifi_accumulation_this_week"):
            bits.append("IFI accumulation bar this week")
        if "monthly_green" in r["checks"] and "last_month_met" in r:
            bits.append(f"{r['last_month']} monthly {'met' if r['last_month_met'] else 'not met'}")
        out.append(f"{r['symbol']}: " + (", ".join(bits) or "no defending bar yet"))
    return out
