"""Build the event table: every accumulation event in the history with its features and (if resolved) its outcome."""
from __future__ import annotations

from datetime import datetime

import numpy as np
import pandas as pd

from weekscan import scan
from weekscan.marketdata import weekly
from weekscan.run import CFG as WCFG
from weekscan.universe import map_etfs

from . import events as ev
from . import features as ft


def group_map(u: pd.DataFrame, gser: dict) -> dict[str, str]:
    """As weekscan.run: the industry ETF if it has a state series, else the sector ETF."""
    m = map_etfs(u.copy(), WCFG).set_index("symbol")
    out = {}
    for s, row in m.iterrows():
        g = row["group_etf"] if row["group_etf"] in gser else row["sector_etf"]
        if g in gser:
            out[s] = g
    return out


def build(daily: dict[str, pd.DataFrame], u: pd.DataFrame, cfg: dict, now: datetime, embargo: set[str],
          log=print) -> tuple[pd.DataFrame, pd.Timestamp, dict]:
    """Returns (events, current week, info). Embargoed symbols keep only their current-week events (flagged)."""
    E, oc = cfg["events"], cfg["outcome"]
    uc = WCFG["universe"]
    etfs = sorted(set(WCFG["sector_etfs"].values()) | set(WCFG["industry_etfs"].values()))
    spy_w = weekly(daily[WCFG["benchmark"]], now)
    current = spy_w.index[-1]
    etf_w = {e: weekly(daily[e], now) for e in etfs if e in daily}
    gser = scan.group_states(etf_w, spy_w)
    gfeat = {}
    for e, w in etf_w.items():
        rr = scan.read_weekly(scan.ratio_bars(w, spy_w))
        if rr is not None:
            gfeat[e] = ft.group_frame(rr)
    group_of = group_map(u, gser)
    meta = u.drop_duplicates("symbol").set_index("symbol")
    info = {"stocks": 0, "no_data": 0, "short_history": 0, "no_group": 0, "etfs_with_state": len(gser)}
    per = {}
    acc_sum, st2_sum, cnt = {}, {}, {}
    red_n = above_n = univ_n = None
    for k, s in enumerate(u["symbol"].drop_duplicates()):
        if s not in daily:
            info["no_data"] += 1
            continue
        w = weekly(daily[s], now)
        x = scan.read_weekly(w)
        if x is None:
            info["short_history"] += 1
            continue
        info["stocks"] += 1
        r = ev.records(x, E["window_weeks"], E["pair_signals"])
        el = ev.eligibility(daily[s], w, uc["min_price"], uc["min_dollar_volume"])
        per[s] = (w, x, r, el)
        # universe breadth (all stocks with data, embargoed included: no outcomes involved)
        red = x["ad_washout"].astype(float)
        sma = x["close"].rolling(40, min_periods=40).mean()
        ab = (x["close"] > sma).astype(float).where(sma.notna())
        one = pd.Series(1.0, index=x.index)
        red_n = red if red_n is None else red_n.add(red, fill_value=0)
        above_n = ab.fillna(0) if above_n is None else above_n.add(ab.fillna(0), fill_value=0)
        univ_n = ab.notna().astype(float) if univ_n is None else univ_n.add(ab.notna().astype(float), fill_value=0)
        g = group_of.get(s)
        if g is None:
            info["no_group"] += 1
        else:
            acc = (x["ad_washout"].astype(bool) | x["ad_washout_exit"].astype(bool)).astype(int) \
                .rolling(8, min_periods=1).max().astype(float)
            for d_, v in ((acc_sum, acc), (st2_sum, (x["stage"] >= 2).astype(float)), (cnt, one)):
                d_[g] = v if g not in d_ else d_[g].add(v, fill_value=0.0)
        if (k + 1) % 300 == 0:
            log(f"  read {k + 1} stocks")
    univ = pd.DataFrame({"univ_red_share": red_n / univ_n.replace(0, np.nan),
                         "univ_above_sma40": above_n / univ_n.replace(0, np.nan)})
    mw = {key: weekly(daily[sym], now) for key, sym in cfg["macro"].items() if sym in daily}
    macro = ft.macro_frame(mw, spy_w, univ, cfg["macro"])
    breadth = {g: pd.DataFrame({"breadth_acc": acc_sum[g] / cnt[g], "breadth_stage2": st2_sum[g] / cnt[g]})
               for g in cnt}
    rows = []
    for s, (w, x, r, el) in per.items():
        pos = ev.replay(r, el, WCFG["arm_weeks"], E["block_weeks"], cfg["min_weekly_bars"])
        emb = s in embargo
        if emb:
            live_from = pd.Timestamp(cfg["embargo"]["live_from"])
            pos = [i for i in pos if r.index[i] >= live_from or r.index[i] == current]
        if not pos:
            continue
        sf = ft.stock_frame(x, r, daily[s])
        g = group_of.get(s)
        lr = scan.read_weekly(scan.ratio_bars(w, etf_w[g])) if g in etf_w else None
        sec_etf = WCFG["sector_etfs"].get(meta.at[s, "sector"]) if s in meta.index else None
        for i in pos:
            wk = r.index[i]
            row = {"symbol": s, "week": wk, "group": g or "", "embargoed": emb,
                   "sector": meta.at[s, "sector"] if s in meta.index else "",
                   "sub_industry": meta.at[s, "sub_industry"] if s in meta.index else "",
                   "close": float(x["close"].iloc[i]), "stop": float(r["low"].iloc[i])}
            row.update(sf.iloc[i].to_dict())
            gs = gser[g].get(wk) if g in gser else None
            row["group_state"] = gs if isinstance(gs, str) else "missing"
            row["group_state_code"] = ft.STATE_CODE.get(row["group_state"], np.nan)
            ss = gser[sec_etf].get(wk) if sec_etf in gser else None
            row["sector_state_code"] = ft.STATE_CODE.get(ss, np.nan) if isinstance(ss, str) else np.nan
            row["group_gate_open"] = int(row["group_state"] in WCFG["qualifying_states"])
            b = breadth.get(g)
            row["breadth_acc"] = b["breadth_acc"].get(wk, np.nan) if b is not None else np.nan
            row["breadth_stage2"] = b["breadth_stage2"].get(wk, np.nan) if b is not None else np.nan
            gf = gfeat.get(g)
            for c_ in ("c6_group_at_ma", "group_dist_line", "group_ret_13w"):
                row[c_] = gf[c_].get(wk, np.nan) if gf is not None else np.nan
            row["leader"] = (float(lr.loc[wk, "stage"] >= 1) if lr is not None and wk in lr.index else np.nan)
            row.update(macro.loc[wk].to_dict() if wk in macro.index else {})
            row.update(ev.outcome(w, i, row["stop"], float(x["atr"].iloc[i]), oc))
            rows.append(row)
    out = pd.DataFrame(rows)
    if len(out):
        out = out.sort_values(["week", "symbol"]).reset_index(drop=True)
    info["events"] = int(len(out))
    info["groups"] = len(breadth)
    info["macro_columns"] = [c for c in macro.columns if macro[c].notna().any()]
    info["macro_now"] = macro.loc[current].to_dict() if current in macro.index else {}
    return out, current, info
