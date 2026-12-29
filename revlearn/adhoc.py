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


TRI = {"Sig△": "sig_trig_bull", "Matrix▲": "mx_strong_bull", "A&D▲": "ad_bull_div"}


def ratio_daily(a: pd.DataFrame, b: pd.DataFrame) -> pd.DataFrame:
    """Daily OHLC of a/b (an ETF over SPY). open/close are exact ratios; high/low are approximated by a.high/b.high and
    a.low/b.low, widened to contain open and close. Volume is the ETF's own (A&D flow needs a volume)."""
    j = a.join(b, how="inner", rsuffix="_b").dropna()
    o, c = j["open"] / j["open_b"], j["close"] / j["close_b"]
    h = pd.concat([j["high"] / j["high_b"], o, c], axis=1).max(axis=1)
    lo = pd.concat([j["low"] / j["low_b"], o, c], axis=1).min(axis=1)
    return pd.DataFrame({"open": o, "high": h, "low": lo, "close": c, "volume": j["volume"]})


def green_hits(reads: dict, kind: dict, group_of: dict, gser: dict, forming: dict) -> pd.DataFrame:
    """Green accumulation bar (A&D washout exit) on the last completed week or in the 3 weeks before it, plus a
    Signals triangle (Sig△) or a bullish-divergence triangle (Matrix▲ or A&D▲) in the same 4 weeks."""
    rows = []
    for s, x in reads.items():
        if len(x) < 8:
            continue
        grn = x["ad_washout_exit"].astype(bool).iloc[-4:]
        if not grn.any():
            continue
        gk = [3 - i for i, v in enumerate(grn) if v]                 # weeks ago (0 = last completed week)
        tri = {}
        for lab, col in TRI.items():
            if col in x:
                w = x[col].astype(bool).iloc[-4:]
                ks = [3 - i for i, v in enumerate(w) if v]
                if ks:
                    tri[lab] = min(ks)
        if not tri:
            continue
        g0 = min(gk)
        after = any(k <= g0 for k in tri.values())
        c = float(x["close"].iloc[-1])
        low4 = float(x["low"].iloc[-4:].min())
        g = group_of.get(s, "")
        gs = gser[g].iloc[-1] if g in gser and len(gser[g]) else ""
        fw = forming.get(s)
        fw_flags = ""
        if fw is not None:
            fw_flags = " + ".join(lab for lab, col in [("green bar", "ad_washout_exit"), ("red bar", "ad_washout"),
                                                      *TRI.items()] if col in fw and bool(fw[col])) or "none"
        rows.append({
            "symbol": s, "kind": kind.get(s, "stock"),
            "green_weeks_ago": ", ".join(f"{k}w" if k else "last week" for k in sorted(gk)),
            "green_last_week": 0 in gk,
            "triangles": ", ".join(f"{lab} {'last week' if k == 0 else f'{k}w ago'}" for lab, k in sorted(tri.items(), key=lambda t: t[1])),
            "signals_tri": "Sig△" in tri, "div_tri": ("Matrix▲" in tri) or ("A&D▲" in tri),
            "triangle_on_or_after_green": after,
            "close": c, "low_4w": low4, "stop_pct": (c - low4) / c if c else np.nan,
            "group": g, "group_state": gs if isinstance(gs, str) else "",
            "down_count": int(x["tr_count"].iloc[-1]) if "tr_count" in x and x["tr_count_dir"].iloc[-1] == -1 else 0,
            "forming_week": fw_flags})
    df = pd.DataFrame(rows)
    if len(df):
        df["gate_open"] = df["group_state"].isin(WCFG["qualifying_states"])
        df = df.sort_values(["green_last_week", "triangle_on_or_after_green", "gate_open", "stop_pct"],
                            ascending=[False, False, False, True]).reset_index(drop=True)
    return df


def run_green(out: Path, now: datetime | None = None, log=print) -> dict:
    """Owner's Dec 29 request: green accumulation completions (last week or the 3 weeks before) with a recent Signals
    triangle or bullish-divergence triangle, across all S&P 1500 stocks, the sector/industry ETFs, and every ETF/SPY ratio."""
    now = now or datetime.now(timezone.utc)
    universe, _ = fetch(WCFG["universe"]["sources"])
    etfs = sorted(set(WCFG["sector_etfs"].values()) | set(WCFG["industry_etfs"].values()))
    bench = WCFG["benchmark"]
    daily, _ = md.daily(sorted(set(universe["symbol"])) + etfs + [bench], WCFG["history"])
    spy_d = daily[bench]
    last_day = spy_d.index[-1]
    fri_f = last_day + timedelta(days=(4 - last_day.weekday()) % 7)         # forming week
    fri = fri_f - timedelta(days=7) if fri_f.date() >= now.date() else fri_f  # last completed week
    incl = datetime.combine((fri + timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
    incl_f = datetime.combine((fri_f + timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
    wk = lambda d, t=incl: md.weekly(d, t)  # noqa: E731
    spy_w = wk(spy_d)
    gser = scan.group_states({e: wk(daily[e]) for e in etfs if e in daily}, spy_w)
    group_of = group_map(universe, gser)
    uc = WCFG["universe"]
    series, kind = {}, {}
    for s in sorted(set(universe["symbol"])):
        d = daily.get(s)
        if d is None or len(d) < 60:
            continue
        dv = float((d["close"] * d["volume"]).tail(20).mean())
        if float(d["close"].iloc[-1]) < uc["min_price"] or dv < uc["min_dollar_volume"]:
            continue
        series[s], kind[s] = d, "stock"
    for e in etfs + [bench]:
        if e in daily:
            series[e], kind[e] = daily[e], "ETF"
    for e in etfs:
        if e in daily:
            series[f"{e}/{bench}"], kind[f"{e}/{bench}"] = ratio_daily(daily[e], spy_d), "ratio"
    reads, forming = {}, {}
    for k, (s, d) in enumerate(series.items()):
        try:
            x = scan.read_weekly(wk(d))
            if x is not None and x.index[-1] == pd.Timestamp(fri.date()):
                reads[s] = x
            if fri_f != fri:
                y = scan.read_weekly(wk(d, incl_f))
                if y is not None and y.index[-1] == pd.Timestamp(fri_f.date()):
                    forming[s] = y.iloc[-1]
        except Exception as ex:  # noqa: BLE001
            log(f"  {s}: {ex}")
        if (k + 1) % 400 == 0:
            log(f"  read {k + 1}")
    for r in [r for r in list(reads) if kind.get(r) == "ratio"]:
        e = r.split("/")[0]
        group_of.setdefault(r, e if e in gser else "")
    df = green_hits(reads, kind, group_of, gser, forming)
    d = out / "adhoc" / f"green-{fri.date()}"
    d.mkdir(parents=True, exist_ok=True)
    df.to_csv(d / "scan.csv", index=False)
    n_k = {k: sum(1 for s in reads if kind.get(s) == k) for k in ("stock", "ETF", "ratio")}
    L = [f"# Green accumulation completions + triangles · weeks ending {(fri - timedelta(days=21)).date()} to {fri.date()}", "",
         f"_Read {n_k['stock']} liquid stocks, {n_k['ETF']} ETFs and {n_k['ratio']} ETF/{bench} ratios on closed weekly bars "
         f"(data to {last_day.date()}). {len(df)} hits._", "",
         "- **Green completion** = A&D green accumulation bar (washout exit) on the last completed week or one of the 3 weeks before.",
         "- **Plus** a Signals triangle (Sig△) or a bullish-divergence triangle (Matrix▲ or A&D▲) in the same 4 weeks.",
         "- *after green* = the triangle came on or after the green bar's week. Stop = 4-week low.",
         f"- *forming week* = flags on the week ending {fri_f.date()} so far (repaints; provisional).",
         f"- Ratio rows are ETF ÷ {bench} daily bars aggregated to weeks (high/low approximated; volume = the ETF's).", ""]
    for k, title in (("ratio", f"ETF / {bench} ratios"), ("ETF", "ETFs"), ("stock", "Stocks")):
        for lw, sub_t in ((True, "green completion LAST week"), (False, "green completion 1–3 weeks ago")):
            sub = df[(df["kind"] == k) & (df["green_last_week"] == lw)] if len(df) else df
            L += [f"## {title}: {sub_t} ({len(sub)})", ""]
            if len(sub):
                L += ["| symbol | green bar | triangles | after green | close | 4-week low (stop) | group | down count | forming week |",
                      "|---|---|---|---|---|---|---|---|---|"]
                for r in sub.to_dict("records"):
                    L.append(f"| {r['symbol']} | {r['green_weeks_ago']} | {r['triangles']} | {'yes' if r['triangle_on_or_after_green'] else 'before'} | "
                             f"{r['close']:.4g} | {r['low_4w']:.4g} ({r['stop_pct']:.0%}) | {r['group']} {r['group_state']}"
                             f"{' ✓' if r['gate_open'] else ''} | {r['down_count'] or ''} | {r['forming_week']} |")
            L.append("")
    (d / "SCAN.md").write_text("\n".join(L))
    res = {"mode": "green", "last_completed_week": str(fri.date()), "forming_week": str(fri_f.date()),
           "data_to": str(last_day.date()), "read": n_k, "hits": int(len(df)),
           "by_kind": df["kind"].value_counts().to_dict() if len(df) else {}}
    (d / "RUN.json").write_text(json.dumps(res, indent=1))
    return res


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
    ap.add_argument("--green", action="store_true", help="green completions (4 weeks) + Sig△/divergence triangles, incl. ETF/SPY ratios")
    a = ap.parse_args(argv)
    if a.green:
        print(json.dumps(run_green(out_dir(a.out)), indent=1))
        return 0
    print(json.dumps(run(out_dir(a.out), closed=a.closed), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
