"""Rank names by this week's strength (owner request, Dec 31, 2026).

  python -m revlearn.rank_week PIPR:KCE FIS:XLF ... [--start 2026-12-28] [--stops PIPR=..,..]

Metrics over the sessions from --start to the latest close (SPY red day = SPY close below its prior close):
  - SPY red days: average % change, worst % change, and how many closed green (close > open);
  - week change vs SPY and vs the name's group ETF;
  - up/down volume: average volume on green days / on red days this week, and the week's volume vs 20-day average;
  - RSI(14) now and its change over the week;
  - distance above the 4-week low.
Composite = average of the ranks of: SPY-red-day average, green-on-SPY-red count, week vs SPY, week vs group,
up/down volume, RSI change, cushion above the 4-week low. Writes analysis/rank-week-<date>/REPORT.md.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from .dips import load
from .run import out_dir


def rsi(c: pd.Series, n: int = 14) -> pd.Series:
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def run(pairs: list[tuple[str, str]], start: str, out: Path, note: dict) -> dict:
    syms = sorted({s for s, _ in pairs} | {g for _, g in pairs if g} | {"SPY"})
    data = load(syms, period="1y")
    spy = data["SPY"]
    st = pd.Timestamp(start)
    wk_idx = spy.index[spy.index >= st]
    prev = spy.index[spy.index < st][-1]
    spy_chg = spy["close"].pct_change()
    red = [d for d in wk_idx if spy_chg.loc[d] < 0]
    rows = []
    for s, g in pairs:
        if s not in data:
            continue
        x = data[s]
        if prev not in x.index or not set(wk_idx) <= set(x.index):
            continue
        chg = x["close"].pct_change()
        w = x.loc[wk_idx]
        green = w["close"] > w["open"]
        on_red = chg.loc[red] if red else pd.Series(dtype=float)
        v20 = x["volume"].rolling(20).mean().loc[prev]
        gv = w["volume"][green].mean() if green.any() else 0.0
        rv = w["volume"][~green].mean() if (~green).any() else np.nan
        r = rsi(x["close"])
        wk = float(x["close"].iloc[-1] / x["close"].loc[prev] - 1)
        spy_wk = float(spy["close"].iloc[-1] / spy["close"].loc[prev] - 1)
        g_wk = float(data[g]["close"].iloc[-1] / data[g]["close"].loc[prev] - 1) if g in data else np.nan
        low4 = float(x["low"].iloc[-20:].min())
        rows.append({
            "symbol": s, "group": g, "close": float(x["close"].iloc[-1]),
            "red_avg": float(on_red.mean()) if len(on_red) else np.nan,
            "red_worst": float(on_red.min()) if len(on_red) else np.nan,
            "green_on_red": int((x.loc[red, "close"] > x.loc[red, "open"]).sum()) if red else 0,
            "week": wk, "vs_spy": wk - spy_wk, "vs_group": wk - g_wk if g_wk == g_wk else np.nan,
            "updown_vol": (gv / rv) if rv == rv and rv else (np.inf if gv else np.nan),
            "week_vol_x": float(w["volume"].mean() / v20) if v20 else np.nan,
            "green_days": int(green.sum()), "days": len(w),
            "rsi": float(r.iloc[-1]), "rsi_chg": float(r.iloc[-1] - r.loc[prev]),
            "cushion": float(x["close"].iloc[-1] / low4 - 1), "low_4w": low4,
            "note": note.get(s, "")})
    df = pd.DataFrame(rows)
    keys = {"red_avg": True, "green_on_red": True, "vs_spy": True, "vs_group": True, "updown_vol": True,
            "rsi_chg": True, "cushion": True}
    for k, hi in keys.items():
        df[f"r_{k}"] = df[k].rank(ascending=not hi, na_option="bottom")
    df["score"] = df[[f"r_{k}" for k in keys]].mean(axis=1)
    df = df.sort_values("score").reset_index(drop=True)
    day = datetime.now(timezone.utc).date()
    d = out / "analysis" / f"rank-week-{day}"
    d.mkdir(parents=True, exist_ok=True)
    df.to_csv(d / "rank.csv", index=False)
    pct = lambda v: "" if v != v else f"{v:+.1%}"  # noqa: E731
    spy_days = ", ".join(f"{t.date()} {spy_chg.loc[t]:+.2%}" for t in wk_idx)
    L = [f"# This week's strength ranking · {wk_idx[0].date()} to {wk_idx[-1].date()}", "",
         f"SPY by day: {spy_days}. SPY red days used: {', '.join(str(t.date()) for t in red) or 'none'}.", "",
         "Composite = mean rank of: avg % on SPY red days, green closes on SPY red days, week vs SPY, week vs group, "
         "up/down volume (avg green-day volume / avg red-day volume), RSI change, cushion above the 4-week low.", "",
         "| rank | name | group | close | avg on SPY red days | worst | green on SPY red | week | vs SPY | vs group | up/down vol | week vol vs 20d | RSI (chg) | above 4-wk low | note |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(df.to_dict("records"), 1):
        ud = "all green" if r["updown_vol"] == np.inf else ("" if r["updown_vol"] != r["updown_vol"] else f"{r['updown_vol']:.2f}")
        L.append(f"| {i} | **{r['symbol']}** | {r['group']} | {r['close']:.2f} | {pct(r['red_avg'])} | {pct(r['red_worst'])} | "
                 f"{r['green_on_red']}/{len(red)} | {pct(r['week'])} | {100 * r['vs_spy']:+.1f} | "
                 f"{'' if r['vs_group'] != r['vs_group'] else f'{100 * r['vs_group']:+.1f}'} | {ud} ({r['green_days']}/{r['days']} green) | "
                 f"{r['week_vol_x']:.2f}× | {r['rsi']:.0f} ({r['rsi_chg']:+.1f}) | {pct(r['cushion'])} | {r['note']} |")
    (d / "REPORT.md").write_text("\n".join(L) + "\n")
    res = {"week": [str(wk_idx[0].date()), str(wk_idx[-1].date())], "spy_red_days": [str(t.date()) for t in red],
           "rank": list(df["symbol"])}
    (d / "RUN.json").write_text(json.dumps(res, indent=1))
    return res


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="revlearn.rank_week")
    ap.add_argument("pairs", nargs="+", help="SYM:GROUP_ETF")
    ap.add_argument("--start", required=True)
    ap.add_argument("--note", action="append", default=[], help="SYM=text")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    pairs = [(p.split(":")[0].upper(), (p.split(":") + [""])[1].upper()) for p in a.pairs]
    note = dict(n.split("=", 1) for n in a.note)
    print(json.dumps(run(pairs, a.start, out_dir(a.out), note), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
