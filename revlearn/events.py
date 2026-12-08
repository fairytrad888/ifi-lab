"""Accumulation events and their outcomes (weekly bars, point in time).

Event   = the live weekscan v1.1 arm: a red A&D accumulation bar (washout) inside a 4-week window paired with another
          bullish signal (Signals trigger, A&D divergence, Matrix divergence, completed down-9, green bar), with
          something new this week, the stock liquid, and not already armed. One event per stock per `block_weeks`.
          Same logic as weekscan.scan.step without the group release (the group state becomes a feature instead).
          The tests check it against weekscan.scan.step week by week.
Outcome = entry at the next weekly open; stop = the event window's lowest low, exited on a weekly close below it.
          success (label 1) = a weekly high reaches entry + target_r x max(risk, min_risk_atr x weekly ATR) before the
          stop exit, within `horizon_weeks`. A week that does both counts as the stop. The outcome is "resolved" in
          the week it is decided; only resolved outcomes are ever used for learning at a given date.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from weekscan import scan


def records(x: pd.DataFrame, window: int, pair: list[str]) -> pd.DataFrame:
    """weekscan.scan.week_records for every week at once (cond, new, window low) plus the pairing detail."""
    red = x["ad_washout"].astype(bool)
    flags = {k: scan._flag(x, k).astype(bool) for k in pair}

    def roll(s: pd.Series) -> pd.Series:
        return s.astype(bool).astype(int).rolling(window, min_periods=1).max().astype(bool)

    seen = {k: roll(f) for k, f in flags.items()}
    r = pd.DataFrame(index=x.index)
    r["cond"] = roll(red) & pd.concat(seen.values(), axis=1).any(axis=1)
    r["new"] = red | pd.concat(flags.values(), axis=1).any(axis=1)
    r["low"] = x["low"].rolling(window, min_periods=1).min()
    r["close"] = x["close"]
    for k in pair:
        r[f"f_{k}"] = seen[k].astype(int)
    r["n_types"] = pd.concat(seen.values(), axis=1).sum(axis=1).astype(int)
    pos = np.arange(len(x), dtype=float)
    last_red = pd.Series(np.where(red.to_numpy(), pos, np.nan), index=x.index).ffill().to_numpy()
    age = pos - last_red
    r["red_age"] = np.where(age < window, age, np.nan)
    r["flow_min"] = x["ad_flow"].rolling(window, min_periods=1).min() if "ad_flow" in x else np.nan
    return r


def eligibility(daily: pd.DataFrame, wk: pd.DataFrame, min_price: float, min_dv: float) -> pd.Series:
    """Liquidity at each week: price as traded then (x split_factor when the data has it) and 20-day dollar volume."""
    dv = (daily["close"] * daily["volume"]).rolling(20, min_periods=20).mean()
    dvw = dv.resample("W-FRI").last().reindex(wk.index)
    fw = (daily["split_factor"].resample("W-FRI").last().reindex(wk.index).fillna(1.0)
          if "split_factor" in daily.columns else pd.Series(1.0, index=wk.index))
    return ((wk["close"] * fw >= min_price) & (dvw >= min_dv)).fillna(False).astype(bool)


def _weeks(a: pd.Timestamp, b: pd.Timestamp) -> int:
    return int(round((b - a).days / 7))


def replay(rec: pd.DataFrame, elig: pd.Series, arm_weeks: int, block_weeks: int, min_bars: int) -> list[int]:
    """weekscan.scan.step for one stock, without release. Returns the positions of events (new arms)."""
    weeks = rec.index
    cond, new = rec["cond"].to_numpy(), rec["new"].to_numpy()
    low, close = rec["low"].to_numpy(), rec["close"].to_numpy()
    el = elig.reindex(weeks).fillna(False).to_numpy(dtype=bool)
    armed_w, armed_low, last_ev, out = None, np.nan, None, []
    for i, w in enumerate(weeks):
        if armed_w is not None and (close[i] < armed_low or _weeks(armed_w, w) > arm_weeks):
            armed_w = None
        if cond[i] and el[i]:
            if armed_w is not None:
                armed_low = min(armed_low, low[i])
            elif new[i]:
                armed_w, armed_low = w, low[i]
                if i >= min_bars - 1 and (last_ev is None or _weeks(last_ev, w) >= block_weeks):
                    out.append(i)
                    last_ev = w
    return out


def outcome(w: pd.DataFrame, i: int, stop: float, atr: float, oc: dict) -> dict:
    """Outcome of an event at weekly position i (bars after i only). Unresolved -> resolved=False."""
    n, H = len(w), oc["horizon_weeks"]
    res = {"entry": np.nan, "risk_pct": np.nan, "label": np.nan, "r": np.nan, "ret": np.nan, "mfe": np.nan,
           "exit_reason": "", "resolved": False, "resolved_week": None, "weeks_held": np.nan}
    if i + 1 >= n:
        res["exit_reason"] = "pending entry"
        return res
    entry = float(w["open"].iloc[i + 1])
    res["entry"] = entry
    if not entry > stop:
        res.update(exit_reason="opened below the stop (not traded)", resolved=True,
                   resolved_week=w.index[i + 1], weeks_held=0)
        return res
    risk = entry - stop
    rk = max(risk, oc["min_risk_atr"] * atr) if atr == atr else risk
    target = entry + oc["target_r"] * rk
    res["risk_pct"] = risk / entry
    cost = oc["cost_per_side"] * 2
    hi_max = -np.inf
    for k in range(i + 1, min(i + H, n - 1) + 1):
        hi, cl = float(w["high"].iloc[k]), float(w["close"].iloc[k])
        hi_max = max(hi_max, hi)
        if cl < stop:
            exit_px, lab, why = cl, 0, "stop (weekly close below the window low)"
        elif hi >= target:
            exit_px, lab, why = target, 1, f"target {oc['target_r']:g}R reached"
        elif k == i + H:
            exit_px, lab, why = cl, 0, f"time ({H} weeks)"
        else:
            continue
        res.update(label=lab, r=(exit_px - entry) / risk - cost * entry / risk, ret=exit_px / entry - 1 - cost,
                   mfe=hi_max / entry - 1, exit_reason=why, resolved=True, resolved_week=w.index[k],
                   weeks_held=k - i)
        return res
    res["exit_reason"] = "open"
    res["mfe"] = hi_max / entry - 1 if hi_max > -np.inf else np.nan
    return res
