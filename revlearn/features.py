"""Point-in-time features at the event week: the chart's character and the macro landscape.

Every column at week i uses bars up to and including week i only (the tests truncate the data and check this).

Chart character (stock):
  c1_decisive        close in the top 40% of the range, upper wick <= 25% of range, body >= 0.3 weekly ATR (T2 C1)
  c2_rejection_wick  green week whose upper wick >= its body (T2 C2, a caution)
  c3_prior_held      a green accumulation bar 9-104 weeks earlier was followed (within 13 weeks, as known by week i)
                     by a close >= 15% higher before any close below that bar's low (T2 C3, made causal)
  first_accumulation no green accumulation bar in the prior 104 weeks (pair 27's "no earlier pattern")
  c4_new_2y_low      the window low is below the lowest low of weeks i-104 .. i-5 ("foreign" level, T2 C4)
  c5_unrepaired_gap  a daily gap down >= 1 daily ATR in the last 20 sessions and no repair (no A&D / Matrix
                     divergence in 4 weeks, low not above last week's low) (T2 C5)
  c6_group_at_ma     group/SPY ratio within 2% of its Trend line, below it 4 weeks earlier (T2 C6)
  c7_exhaustion      down count >= 7 now, or a down-9 completed in the last 2 weeks (T2 C7)
  plus: candle shape, stop width, depth below the 2-year high, 40-week average slope and distance, prior returns,
  volume surge, RSI, stage, pairing-signal mix, group state, group breadth, leader (stock/group ratio stage >= 1).
Macro landscape (market, same for every stock that week):
  SPY drawdown / trend / 13-week return, VIX level, 52-week percentile and term structure, 10y yield change,
  10y-3m curve, credit (HYG/IEF), dollar (UUP), copper/gold, equal-weight and small-cap vs SPY, and the universe's own
  breadth: share of stocks with a red accumulation bar this week and share above their 40-week average.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

STATE_CODE = {"bullish": 2, "basing": 1, "neutral": 0, "bearish": -1}


def stock_frame(x: pd.DataFrame, rec: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    """Per-week chart-character features for one stock (x = weekscan read of weekly bars)."""
    o, h, l, c, v = (x[k] for k in ("open", "high", "low", "close", "volume"))
    atr = x["atr"]
    rng = (h - l).replace(0, np.nan)
    body = c - o
    upw = h - np.maximum(o, c)
    f = pd.DataFrame(index=x.index)
    f["close_loc"] = (c - l) / rng
    f["upper_wick_rng"] = upw / rng
    f["body_atr"] = body / atr
    f["range_atr"] = (h - l) / atr
    f["c1_decisive"] = ((f["close_loc"] >= 0.6) & (upw <= 0.25 * (h - l)) & (body >= 0.3 * atr)).astype(int)
    f["c2_rejection_wick"] = ((c > o) & (upw >= body)).astype(int)
    # earlier accumulation that held (causal: only rises already seen by week i count)
    exit_flag = x["ad_washout_exit"].astype(bool).to_numpy()
    cc, ll = c.to_numpy(), l.to_numpy()
    n = len(x)
    ok_week = np.full(n, np.iinfo(np.int64).max)      # week at which exit j proved it held
    for j in np.flatnonzero(exit_flag):
        for k in range(j + 1, min(j + 13, n - 1) + 1):
            if cc[k] < ll[j]:
                break
            if cc[k] >= 1.15 * cc[j]:
                ok_week[j] = k
                break
    c3 = np.zeros(n, dtype=int)
    first = np.zeros(n, dtype=int)
    ex_idx = np.flatnonzero(exit_flag)
    for i in range(n):
        lo, hi = i - 104, i - 9
        js = ex_idx[(ex_idx >= lo) & (ex_idx <= hi)]
        c3[i] = int(bool(len(js)) and bool((ok_week[js] <= i).any()))
        first[i] = int(not ((ex_idx >= i - 104) & (ex_idx <= i - 1)).any())
    f["c3_prior_held"] = c3
    f["first_accumulation"] = first
    f["c4_new_2y_low"] = (rec["low"] < l.shift(5).rolling(100, min_periods=60).min()).astype(int)
    # daily gap down into the event (last 20 sessions up to Friday)
    d = daily
    pc = d["close"].shift(1)
    tr = pd.concat([d["high"] - d["low"], (d["high"] - pc).abs(), (d["low"] - pc).abs()], axis=1).max(axis=1)
    datr = tr.rolling(14, min_periods=14).mean().shift(1)
    gap = ((pc - d["open"]) >= datr).astype(int)
    gap20 = gap.rolling(20, min_periods=1).max().resample("W-FRI").last().reindex(x.index).fillna(0)
    repaired = ((x["ad_bull_div"].astype(bool) | x["mx_strong_bull"].astype(bool)).astype(int)
                .rolling(4, min_periods=1).max().astype(bool)) | (l > l.shift(1))
    f["gap_down_20d"] = gap20.astype(int)
    f["c5_unrepaired_gap"] = ((gap20 > 0) & ~repaired).astype(int)
    f["c7_exhaustion"] = (((x["tr_count_dir"] == -1) & (x["tr_count"] >= 7)) |
                          (x["tr_nine"] == -1) | (x["tr_nine"].shift(1) == -1)).astype(int)
    f["down_count"] = np.where(x["tr_count_dir"] == -1, x["tr_count"], 0)
    # trend and location
    sma40 = c.rolling(40, min_periods=40).mean()
    f["above_sma40"] = (c > sma40).astype(float).where(sma40.notna())
    f["sma40_slope_13w"] = sma40 / sma40.shift(13) - 1
    f["dist_sma40_atr"] = (c - sma40) / atr
    f["depth_2y"] = c / h.rolling(104, min_periods=60).max() - 1
    f["ret_13w"] = c / c.shift(13) - 1
    f["ret_52w"] = c / c.shift(52) - 1
    f["vol_surge"] = v / v.shift(1).rolling(20, min_periods=10).median()
    f["rsi"] = x["mx_rsi"]
    f["stage"] = x["stage"].astype(float)
    f["dist_anchor_atr"] = x["dist_anchor_atr"]
    f["dist_line_atr"] = x["dist_line_atr"]
    f["stop_pct"] = (c - rec["low"]) / c
    f["stop_atr"] = (c - rec["low"]) / atr
    f["atr_pct"] = atr / c
    for k in [col for col in rec.columns if col.startswith("f_")] + ["n_types", "red_age", "flow_min"]:
        f[k] = rec[k]
    return f


def group_frame(ratio_read: pd.DataFrame) -> pd.DataFrame:
    """Group (ETF/SPY ratio) features: C6 at its Trend line from below."""
    c, line = ratio_read["close"], ratio_read["tr_line"]
    g = pd.DataFrame(index=ratio_read.index)
    g["c6_group_at_ma"] = (((c / line - 1).abs() <= 0.02) & (c.shift(4) < line.shift(4))).astype(int)
    g["group_dist_line"] = c / line - 1
    g["group_ret_13w"] = c / c.shift(13) - 1
    return g


def _ret(s: pd.Series, n: int) -> pd.Series:
    return s / s.shift(n) - 1


def macro_frame(mw: dict[str, pd.DataFrame], spy_w: pd.DataFrame, univ: pd.DataFrame, m: dict) -> pd.DataFrame:
    """Weekly macro landscape. mw: macro key -> weekly bars (missing keys -> blank columns)."""
    idx = spy_w.index
    c = spy_w["close"]
    out = pd.DataFrame(index=idx)
    sma40 = c.rolling(40, min_periods=40).mean()
    out["spy_dd_52w"] = c / spy_w["high"].rolling(52, min_periods=26).max() - 1
    out["spy_above_sma40"] = (c > sma40).astype(float).where(sma40.notna())
    out["spy_sma40_slope"] = sma40 / sma40.shift(13) - 1
    out["spy_ret_13w"] = _ret(c, 13)
    out["spy_ret_4w"] = _ret(c, 4)

    def col(key):
        w = mw.get(key)
        return None if w is None or w.empty else w["close"].reindex(idx).ffill(limit=2)

    vix, vix3m = col("vix"), col("vix3m")
    if vix is not None:
        out["vix"] = vix
        out["vix_pct_52w"] = vix.rolling(52, min_periods=26).rank(pct=True)
        out["vix_chg_4w"] = vix - vix.shift(4)
    if vix is not None and vix3m is not None:
        out["vix_term"] = vix / vix3m
    tnx, irx = col("tnx"), col("irx")
    if tnx is not None:
        out["yield10_chg_13w"] = tnx - tnx.shift(13)
    if tnx is not None and irx is not None:
        out["curve_10y_3m"] = tnx - irx
    for name, a, b in (("credit_13w", "hyg", "ief"), ("copper_gold_13w", "copper", "gold"),
                       ("equal_weight_13w", "rsp", None), ("small_caps_13w", "iwm", None)):
        sa = col(a)
        sb = col(b) if b else c
        if sa is not None and sb is not None:
            out[name] = _ret(sa / sb, 13)
    usd = col("usd")
    if usd is not None:
        out["usd_13w"] = _ret(usd, 13)
    for k in univ.columns:
        out[k] = univ[k].reindex(idx)
    return out
