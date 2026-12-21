"""Ad-hoc mid-week scan on the DEVELOPING weekly bar (owner request, Dec 15).

  python -m revlearn.adhoc [--out DIR]

Lists S&P 1500 stocks (liquid: price >= $5, >= $20M a day) where, on the week still forming:
  A. an A&D accumulation bar is showing: red (washout, flow <= 2.3) or green (washout exit); or
  B. an accumulation bar (red or green) closed in one of the previous 3 completed weeks, and a NEW bullish flag is
     showing this week: Signals bull trigger (Sig△) or Matrix bull divergence (green Matrix triangle).
The forming bar repaints. Odds that a weekly signal seen mid-week is still there at Friday's close (developing-bar
audit, Nov 10; quarter of the week elapsed Q1..Q4): red 39/48/54/63%, green exit 76/79/82/86%, Signals trigger
about 75-96%. Every hit is provisional until the week closes; the Saturday runs use closed bars only.
"""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from weekscan import marketdata as md
from weekscan import scan
from weekscan.run import CFG as WCFG
from weekscan.universe import fetch

from .dataset import group_map
from .run import out_dir

ODDS = {"red": [39, 48, 54, 63], "green": [76, 79, 82, 86], "trigger": [79, 84, 89, 96]}


def week_progress(last_day: pd.Timestamp) -> int:
    """Quarter of the trading week elapsed (0..3) from the weekday of the last daily bar."""
    return min(3, max(0, int(last_day.weekday() * 4 / 5)))


def scan_reads(reads: dict, daily: dict, group_of: dict, gser: dict, uc: dict) -> pd.DataFrame:
    rows = []
    for s, x in reads.items():
        if len(x) < 5:
            continue
        d = daily[s]
        dv = float((d["close"] * d["volume"]).tail(20).mean())
        c = float(x["close"].iloc[-1])
        if c < uc["min_price"] or dv < uc["min_dollar_volume"]:
            continue
        red, grn = x["ad_washout"].astype(bool), x["ad_washout_exit"].astype(bool)
        trig, mx = x["sig_trig_bull"].astype(bool), x["mx_strong_bull"].astype(bool)
        a_red, a_grn = bool(red.iloc[-1]), bool(grn.iloc[-1])
        prior = [k for k in (1, 2, 3) if red.iloc[-1 - k] or grn.iloc[-1 - k]]
        new_trig = bool(trig.iloc[-1]) and not bool(trig.iloc[-2])
        new_mx = bool(mx.iloc[-1]) and not bool(mx.iloc[-2])
        rule_a = a_red or a_grn
        rule_b = bool(prior) and (new_trig or new_mx)
        if not (rule_a or rule_b):
            continue
        g = group_of.get(s, "")
        gs = gser[g].iloc[-2] if g in gser and len(gser[g]) > 1 else ""
        low4 = float(x["low"].iloc[-4:].min())
        rows.append({
            "symbol": s, "rule": "+".join(r for r, on in (("A", rule_a), ("B", rule_b)) if on),
            "this_week": " + ".join(t for t, on in (("red bar", a_red), ("green bar", a_grn), ("Sig△", bool(trig.iloc[-1])),
                                                    ("Matrix▲", bool(mx.iloc[-1]))) if on),
            "prior_acc": ", ".join(f"{k}w ago {'red' if red.iloc[-1 - k] else 'green'}" for k in prior),
            "close": c, "week_open": float(x["open"].iloc[-1]), "low_4w": low4, "stop_pct": (c - low4) / c,
            "group": g, "group_state_last_week": gs if isinstance(gs, str) else "",
            "down_count": int(x["tr_count"].iloc[-1]) if x["tr_count_dir"].iloc[-1] == -1 else 0,
            "dollar_vol_m": dv / 1e6})
    df = pd.DataFrame(rows)
    if len(df):
        df["gate_open"] = df["group_state_last_week"].isin(WCFG["qualifying_states"])
        df = df.sort_values(["rule", "gate_open", "stop_pct"], ascending=[False, False, True]).reset_index(drop=True)
    return df


def run(out: Path, now: datetime | None = None, universe=None, daily=None, log=print, closed: bool = False) -> dict:
    now = now or datetime.now(timezone.utc)
    if universe is None:
        universe, _ = fetch(WCFG["universe"]["sources"])
    etfs = sorted(set(WCFG["sector_etfs"].values()) | set(WCFG["industry_etfs"].values()))
    if daily is None:
        daily, _ = md.daily(sorted(set(universe["symbol"])) + etfs + [WCFG["benchmark"]], WCFG["history"])
    spy_d = daily[WCFG["benchmark"]]
    last_day = spy_d.index[-1]
    fri = last_day + timedelta(days=(4 - last_day.weekday()) % 7)
    if closed and fri.date() >= now.date():                 # use the last COMPLETED week instead of the forming one
        fri = fri - timedelta(days=7)
    incl = datetime.combine((fri + timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
    wk = lambda d: md.weekly(d, incl)  # noqa: E731  (includes the forming week ending `fri`)
    spy_w = wk(spy_d)
    gser = scan.group_states({e: wk(daily[e]) for e in etfs if e in daily}, spy_w)
    group_of = group_map(universe, gser)
    reads = {}
    for k, s in enumerate(sorted(set(universe["symbol"]))):
        if s in daily:
            x = scan.read_weekly(wk(daily[s]))
            if x is not None and x.index[-1] == pd.Timestamp(fri.date()):
                reads[s] = x
        if (k + 1) % 400 == 0:
            log(f"  read {k + 1}")
    df = scan_reads(reads, daily, group_of, gser, WCFG["universe"])
    q = 3 if closed else week_progress(last_day)
    tag = f"closed-{fri.date()}" if closed else f"{last_day.date()}"
    d = out / "adhoc" / tag
    d.mkdir(parents=True, exist_ok=True)
    df.to_csv(d / "scan.csv", index=False)
    head = (f"# Weekly accumulation scan · CLOSED week ending {fri.date()}" if closed else
            f"# Mid-week accumulation scan · forming week ending {fri.date()} (data to {last_day.date()} close)")
    sub_ = (f"_{len(reads)} stocks read · {len(df)} hits · liquid only · closed weekly bars (final, no repainting)._"
            if closed else
            f"_{len(reads)} stocks read · {len(df)} hits · liquid only · PROVISIONAL: the weekly bar is still forming "
            f"(Q{q + 1} of the week). Odds a mid-week signal survives Friday's close: red {ODDS['red'][q]}%, green "
            f"{ODDS['green'][q]}%, Signals trigger ~{ODDS['trigger'][q]}%._")
    L = [head, "", sub_, "",
         f"- **A** = red or green accumulation bar on the {'week' if closed else 'forming week'}.",
         "- **B** = accumulation bar in one of the 3 weeks before + a NEW Sig△ or Matrix▲ that week.", ""]
    for rule, title in (("B", "B: prior accumulation + new Sig△ / Matrix▲ this week"),
                        ("A", "A: accumulation bar on the week" if closed else "A: accumulation bar on the forming week")):
        sub = df[df["rule"].str.contains(rule)] if len(df) else df
        L += [f"## {title} ({len(sub)})", ""]
        if len(sub):
            L += ["| stock | this week | prior accumulation | close | 4-week low (stop) | group (last week) | down count |",
                  "|---|---|---|---|---|---|---|"]
            for r in sub.to_dict("records"):
                L.append(f"| {r['symbol']} | {r['this_week']} | {r['prior_acc']} | {r['close']:.2f} | "
                         f"{r['low_4w']:.2f} ({r['stop_pct']:.0%}) | {r['group']} {r['group_state_last_week']}"
                         f"{' ✓' if r['gate_open'] else ''} | {r['down_count'] or ''} |")
        L.append("")
    (d / "SCAN.md").write_text("\n".join(L))
    res = {"closed": closed, "forming_week": str(fri.date()), "data_to": str(last_day.date()), "read": len(reads), "hits": int(len(df)),
           "A": int(df["rule"].str.contains("A").sum()) if len(df) else 0,
           "B": int(df["rule"].str.contains("B").sum()) if len(df) else 0, "quarter": q + 1}
    (d / "RUN.json").write_text(json.dumps(res, indent=1))
    return res


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="revlearn.adhoc")
    ap.add_argument("--out")
    ap.add_argument("--closed", action="store_true", help="scan the last completed week instead of the forming one")
    a = ap.parse_args(argv)
    print(json.dumps(run(out_dir(a.out), closed=a.closed), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
