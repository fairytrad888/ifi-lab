"""How thematic ETFs behave in minor SPY and SMH dips (owner request, Dec 30, 2026).

  python -m revlearn.dips RACK COOL AIS HUMM [--out DIR]

For each benchmark (SPY, SMH) it finds minor dips on daily closes: a fall of at least `thr` from the running peak
(SPY 3%, SMH 5%) and less than `cap` (SPY 10%, SMH 20%), the trough being the lowest close before the benchmark
gets back above that peak (or the latest close, if it hasn't). For every ETF with data over a dip it reports:
  - downside capture: ETF return peak->trough / benchmark return peak->trough (below 1 = fell less);
  - the ETF's own trough date vs the benchmark's (negative = the ETF bottomed first);
  - rebound capture: ETF return trough->+5 and +10 sessions / the benchmark's over the same days.
Plus full-period and 60-day beta/correlation to SPY and SMH, and daily up/down capture.
Writes analysis/dips-<date>/REPORT.md and dips.csv.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from .run import out_dir

BENCH = {"SPY": (0.03, 0.10), "SMH": (0.05, 0.20)}


def load(tickers: list[str], period: str = "5y") -> dict[str, pd.DataFrame]:
    import yfinance as yf
    raw = yf.download(tickers, period=period, interval="1d", group_by="ticker", auto_adjust=True,
                      threads=True, progress=False)
    out = {}
    for t in tickers:
        try:
            sub = raw[t] if isinstance(raw.columns, pd.MultiIndex) else raw
            sub = sub.rename(columns=str.lower)[["open", "high", "low", "close", "volume"]].dropna(subset=["close"])
        except KeyError:
            continue
        sub.index = pd.to_datetime(sub.index).tz_localize(None)
        if len(sub) >= 5:
            out[t] = sub
    return out


def dips(c: pd.Series, thr: float, cap: float) -> list[dict]:
    """Peak-to-trough episodes with drawdown in [thr, cap)."""
    eps, i, n = [], 0, len(c)
    vals, idx = c.to_numpy(), c.index
    peak_i = 0
    while i < n:
        if vals[i] >= vals[peak_i]:
            peak_i = i
            i += 1
            continue
        if vals[i] / vals[peak_i] - 1 <= -thr:                      # in a dip: find trough until recovery
            j, tr = i, i
            while j < n and vals[j] < vals[peak_i]:
                if vals[j] < vals[tr]:
                    tr = j
                j += 1
            dd = vals[tr] / vals[peak_i] - 1
            if dd > -cap:
                eps.append({"peak": idx[peak_i], "trough": idx[tr], "dd": dd, "recovered": j < n,
                            "recover": idx[j] if j < n else None})
            peak_i, i = j if j < n else n - 1, j
            if j >= n:
                break
            continue
        i += 1
    return eps


def stats(x: pd.Series, b: pd.Series) -> dict:
    j = pd.concat([x.pct_change(), b.pct_change()], axis=1, join="inner").dropna()
    if len(j) < 15:
        return {}
    a, m = j.iloc[:, 0], j.iloc[:, 1]
    beta = float(np.cov(a, m)[0, 1] / m.var())
    up, dn = m > 0, m < 0
    t60 = j.tail(60)
    return {"n_days": len(j), "beta": beta, "corr": float(a.corr(m)),
            "beta_60d": float(np.cov(t60.iloc[:, 0], t60.iloc[:, 1])[0, 1] / t60.iloc[:, 1].var()) if len(t60) >= 15 else np.nan,
            "up_capture": float(a[up].mean() / m[up].mean()), "down_capture": float(a[dn].mean() / m[dn].mean())}


def run(etfs: list[str], out: Path) -> dict:
    data = load(etfs + list(BENCH))
    rows, srows = [], []
    for bn, (thr, cap) in BENCH.items():
        if bn not in data:
            continue
        bc = data[bn]["close"]
        for ep in dips(bc, thr, cap):
            pk, tr = ep["peak"], ep["trough"]
            bi = bc.index.get_loc(tr)
            b_dd = ep["dd"]
            fwd = {k: (bc.iloc[min(bi + k, len(bc) - 1)] / bc.loc[tr] - 1) if bi + k < len(bc) else np.nan for k in (5, 10)}
            for e in etfs:
                if e not in data:
                    continue
                c = data[e]["close"]
                if c.index[0] > pk or tr not in c.index:
                    continue
                win = c.loc[pk:ep["recover"] or c.index[-1]]
                e_ret = c.loc[tr] / c.loc[pk] - 1 if pk in c.index else np.nan
                e_tr = win.loc[:tr + pd.Timedelta(days=14)].idxmin()
                lag = int(np.busday_count(tr.date(), e_tr.date())) if e_tr >= tr else -int(np.busday_count(e_tr.date(), tr.date()))
                ei = c.index.get_loc(tr)
                ef = {k: (c.iloc[ei + k] / c.loc[tr] - 1) if ei + k < len(c) else np.nan for k in (5, 10)}
                rows.append({"bench": bn, "etf": e, "peak": pk.date(), "trough": tr.date(), "bench_dd": b_dd,
                             "etf_ret": e_ret, "down_capture": e_ret / b_dd if b_dd else np.nan,
                             "etf_trough": e_tr.date(), "trough_lag_days": lag,
                             "bench_5d": fwd[5], "etf_5d": ef[5], "bench_10d": fwd[10], "etf_10d": ef[10],
                             "rebound_cap_10d": ef[10] / fwd[10] if fwd[10] == fwd[10] and fwd[10] > 0.01 else np.nan,
                             "ongoing": not ep["recovered"]})
        for e in etfs:
            if e in data:
                st = stats(data[e]["close"], bc)
                if st:
                    srows.append({"etf": e, "bench": bn, **st})
    df, sf = pd.DataFrame(rows), pd.DataFrame(srows)
    day = datetime.now(timezone.utc).date()
    d = out / "analysis" / f"dips-{day}"
    d.mkdir(parents=True, exist_ok=True)
    df.to_csv(d / "dips.csv", index=False)
    sf.to_csv(d / "stats.csv", index=False)
    pct = lambda v: "" if v != v else f"{v:+.1%}"  # noqa: E731
    L = [f"# Thematic ETFs in minor SPY / SMH dips · {day}", "",
         "History: " + "; ".join(f"{e} {data[e].index[0].date()} → {data[e].index[-1].date()} ({len(data[e])} days)"
                                 if e in data else f"{e} no data" for e in etfs + list(BENCH)), "",
         "Minor dip = SPY −3% to −10%, SMH −5% to −20%, peak close to lowest close before recovery. "
         "Down capture < 1 = fell less than the benchmark. Lag < 0 = the ETF bottomed before the benchmark. "
         "Rebound capture = ETF 10-day gain after the benchmark's trough / the benchmark's.", ""]
    if len(sf):
        L += ["## Daily sensitivity", "", "| ETF | vs | days | beta | beta 60d | corr | up capture | down capture |",
              "|---|---|---|---|---|---|---|---|"]
        for r in sf.to_dict("records"):
            L.append(f"| {r['etf']} | {r['bench']} | {r['n_days']} | {r['beta']:.2f} | {r['beta_60d']:.2f} | {r['corr']:.2f} | "
                     f"{r['up_capture']:.2f} | {r['down_capture']:.2f} |")
        L.append("")
    for bn in BENCH:
        sub = df[df["bench"] == bn] if len(df) else df
        L += [f"## {bn} minor dips ({sub[['peak']].drop_duplicates().shape[0] if len(sub) else 0} covered)", ""]
        if len(sub):
            L += ["| peak → trough | bench | ETF | ETF move | down capture | ETF trough lag | bench +10d | ETF +10d | rebound capture | |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
            for r in sub.to_dict("records"):
                L.append(f"| {r['peak']} → {r['trough']} | {pct(r['bench_dd'])} | {r['etf']} | {pct(r['etf_ret'])} | "
                         f"{r['down_capture']:.2f} | {r['trough_lag_days']:+d} | {pct(r['bench_10d'])} | {pct(r['etf_10d'])} | "
                         f"{'' if r['rebound_cap_10d'] != r['rebound_cap_10d'] else f'{r['rebound_cap_10d']:.2f}'} | {'ongoing' if r['ongoing'] else ''} |")
            g = sub.groupby("etf").agg(n=("peak", "count"), down=("down_capture", "median"), lag=("trough_lag_days", "median"),
                                       first=("trough_lag_days", lambda v: float((v < 0).mean())),
                                       reb=("rebound_cap_10d", "median"))
            L += ["", "| ETF | dips | median down capture | median trough lag | bottomed first | median rebound capture |",
                  "|---|---|---|---|---|---|"]
            for e, r in g.iterrows():
                L.append(f"| {e} | {int(r['n'])} | {r['down']:.2f} | {r['lag']:+.0f} | {r['first']:.0%} | "
                         f"{'' if r['reb'] != r['reb'] else f'{r['reb']:.2f}'} |")
        L.append("")
    L += ["## Current pullback (from each benchmark's highest close in the last 30 sessions)", "",
          "| vs | peak | bench since peak | ETF | ETF since peak | capture | ETF off its own 30-day high | ETF last 5d vs bench |",
          "|---|---|---|---|---|---|---|---|"]
    for bn in BENCH:
        if bn not in data:
            continue
        bc = data[bn]["close"]
        pk = bc.tail(30).idxmax()
        bm = bc.iloc[-1] / bc.loc[pk] - 1
        b5 = bc.iloc[-1] / bc.iloc[-6] - 1
        for e in etfs:
            if e not in data or pk not in data[e].index:
                continue
            c = data[e]["close"]
            em = c.iloc[-1] / c.loc[pk] - 1
            own = c.iloc[-1] / c.tail(30).max() - 1
            e5 = c.iloc[-1] / c.iloc[-6] - 1
            L.append(f"| {bn} | {pk.date()} | {pct(bm)} | {e} | {pct(em)} | {em / bm:.2f} | {pct(own)} | "
                     f"{pct(e5)} vs {pct(b5)} ({100 * (e5 - b5):+.1f} pp) |" if bm else
                     f"| {bn} | {pk.date()} | 0 (at peak) | {e} | {pct(em)} | – | {pct(own)} | {pct(e5)} vs {pct(b5)} |")
    L.append("")
    (d / "REPORT.md").write_text("\n".join(L))
    res = {"etfs": {e: (str(data[e].index[0].date()), len(data[e])) if e in data else None for e in etfs},
           "dip_rows": len(df)}
    (d / "RUN.json").write_text(json.dumps(res, indent=1, default=str))
    return res


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="revlearn.dips")
    ap.add_argument("etfs", nargs="+")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    print(json.dumps(run([e.upper() for e in a.etfs], out_dir(a.out)), indent=1, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
