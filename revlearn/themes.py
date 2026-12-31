"""Leader / lagger read for a set of theme ETFs vs SMH and SPY (owner request, Dec 31, 2026).

  python -m revlearn.themes RACK COOL AIS HUMM [--anchor 2026-12-18]

Writes analysis/themes-<date>/REPORT.md and paths.csv:
  - returns: today, 5 and 20 sessions, since the anchor close (SMH's Dec 18 peak), since the common start;
  - rank by a blend of 5-day, 20-day and since-anchor returns relative to SMH;
  - for the leader vs the lagger: the date their ratio last bottomed (the divergence start), the gap since, and how
    many of the sessions since the leader beat the lagger;
  - for each ETF: since when its ratio vs SMH has been above (or below) its 20-day average.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .dips import load
from .run import out_dir


def regime_since(r: pd.Series) -> tuple[str, pd.Timestamp]:
    ma = r.rolling(20, min_periods=10).mean()
    above = (r >= ma).dropna()
    cur = bool(above.iloc[-1])
    flips = above[above != cur]
    start = above.index[above.index > flips.index[-1]][0] if len(flips) else above.index[0]
    return ("above" if cur else "below"), start


def run(etfs: list[str], anchor: str, out: Path) -> dict:
    data = load(etfs + ["SMH", "SPY"], period="1y")
    cl = pd.DataFrame({k: v["close"] for k, v in data.items()}).dropna(how="all")
    vol = pd.DataFrame({k: v["volume"] for k, v in data.items()})
    have = [e for e in etfs if e in cl]
    common = cl[have].dropna().index[0]
    a = pd.Timestamp(anchor)
    last = cl.index[-1]
    ret = lambda s, n: float(s.iloc[-1] / s.iloc[-1 - n] - 1)  # noqa: E731
    since = lambda s, t: float(s.iloc[-1] / s.loc[s.index[s.index <= t][-1]] - 1)  # noqa: E731
    rows = []
    for e in have + ["SMH", "SPY"]:
        s = cl[e].dropna()
        v20 = vol[e].rolling(20).mean()
        rows.append({"etf": e, "close": float(s.iloc[-1]), "d1": ret(s, 1), "d5": ret(s, 5), "d20": ret(s, 20),
                     "since_anchor": since(s, a), "since_common": since(s, common),
                     "vol_x": float(vol[e].iloc[-1] / v20.iloc[-1]) if v20.iloc[-1] else float("nan")})
    df = pd.DataFrame(rows).set_index("etf")
    smh = df.loc["SMH"]
    for k in ("d1", "d5", "d20", "since_anchor", "since_common"):
        df[f"{k}_vs_smh"] = df[k] - smh[k]
    th = df.loc[have].copy()
    th["score"] = th[["d5_vs_smh", "d20_vs_smh", "since_anchor_vs_smh"]].rank().sum(axis=1)
    th = th.sort_values("score", ascending=False)
    leader, lagger = th.index[0], th.index[-1]
    pair = (cl[leader] / cl[lagger]).dropna()
    win = pair.loc[pair.index >= last - pd.Timedelta(days=120)]
    lo_d = win.idxmin()
    after = (cl[leader].pct_change() - cl[lagger].pct_change()).loc[lo_d:].iloc[1:]
    gap = float(pair.iloc[-1] / pair.loc[lo_d] - 1)
    reg = {e: regime_since(cl[e] / cl["SMH"]) for e in have}
    # pairwise: every theme ETF vs every other since the anchor
    day = datetime.now(timezone.utc).date()
    d = out / "analysis" / f"themes-{day}"
    d.mkdir(parents=True, exist_ok=True)
    paths = (cl[have + ["SMH", "SPY"]].loc[common:] / cl[have + ["SMH", "SPY"]].loc[common]).round(4)
    paths.to_csv(d / "paths.csv")
    pct = lambda x: f"{x:+.1%}"  # noqa: E731
    L = [f"# AI theme ETFs: leader and lagger · close {last.date()}", "",
         f"Anchor = {a.date()} close (SMH's last peak). Common start = {common.date()} (all four trading).", "",
         "| rank | ETF | close | today | 5d | 20d | since anchor | since common start | volume vs 20d | ratio vs SMH vs its 20d avg |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for i, (e, r) in enumerate(th.iterrows(), 1):
        st, t0 = reg[e]
        L.append(f"| {i} | **{e}** | {r['close']:.2f} | {pct(r['d1'])} ({100 * r['d1_vs_smh']:+.1f}) | {pct(r['d5'])} "
                 f"({100 * r['d5_vs_smh']:+.1f}) | {pct(r['d20'])} ({100 * r['d20_vs_smh']:+.1f}) | {pct(r['since_anchor'])} "
                 f"({100 * r['since_anchor_vs_smh']:+.1f}) | {pct(r['since_common'])} | {r['vol_x']:.2f}× | {st} since {t0.date()} |")
    for e in ("SMH", "SPY"):
        r = df.loc[e]
        L.append(f"| – | {e} | {r['close']:.2f} | {pct(r['d1'])} | {pct(r['d5'])} | {pct(r['d20'])} | {pct(r['since_anchor'])} | "
                 f"{pct(r['since_common'])} | {r['vol_x']:.2f}× | |")
    L += ["", "(points vs SMH in brackets)", "",
          f"## Leader {leader} vs lagger {lagger}", "",
          f"- Their ratio last bottomed on **{lo_d.date()}** (lowest {leader}/{lagger} in the last 120 days): that is where the divergence starts.",
          f"- Since then {leader} has gained {pct(gap)} on {lagger}, beating it on {int((after > 0).sum())} of {len(after)} sessions.",
          f"- {leader}: {pct(since(cl[leader], lo_d))} since {lo_d.date()}; {lagger}: {pct(since(cl[lagger], lo_d))}; SMH: {pct(since(cl['SMH'], lo_d))}.", ""]
    L += ["## Pairwise since the anchor (row minus column, points)", "", "| | " + " | ".join(have) + " |",
          "|---" * (len(have) + 1) + "|"]
    for x in have:
        L.append(f"| {x} | " + " | ".join("" if x == y else f"{100 * (df.loc[x, 'since_anchor'] - df.loc[y, 'since_anchor']):+.1f}"
                                          for y in have) + " |")
    (d / "REPORT.md").write_text("\n".join(L) + "\n")
    res = {"close": str(last.date()), "leader": leader, "lagger": lagger, "divergence_start": str(lo_d.date()),
           "gap": gap, "rank": list(th.index)}
    (d / "RUN.json").write_text(json.dumps(res, indent=1))
    return res


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="revlearn.themes")
    ap.add_argument("etfs", nargs="+")
    ap.add_argument("--anchor", default="2026-12-18")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    print(json.dumps(run([e.upper() for e in a.etfs], a.anchor, out_dir(a.out)), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
