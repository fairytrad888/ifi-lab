"""Walk-forward learning: which chart character and macro landscape go with a reversal up.

Honesty rules built in:
- A model used at date T is trained only on outcomes resolved before T (no event whose 13 weeks are still running).
- Its skill is measured walk-forward: each test year is predicted by a model fitted only on earlier resolved outcomes.
- The probability is called "trusted" only if, on the last `eval_years` walk-forward years, it beats the running base
  rate (Brier skill > 0) and the week-cluster bootstrap 90% CI of its AUC is above 0.5. Otherwise the report says the
  model is not yet better than the base rate, and the ranking is shown as a hypothesis only.
- Probabilities are calibrated (isotonic) on the walk-forward predictions, which are all out of sample.
"""
from __future__ import annotations

import hashlib
import json
import warnings

import numpy as np
import pandas as pd

META = {"symbol", "week", "group", "embargoed", "sector", "sub_industry", "close", "stop", "group_state",
        "entry", "risk_pct", "label", "r", "ret", "mfe", "exit_reason", "resolved", "resolved_week", "weeks_held"}

LABELS = {
    "c1_decisive": "decisive accumulation candle", "c2_rejection_wick": "upper-wick rejection on a green week",
    "c3_prior_held": "an earlier accumulation held (buyers defended before)",
    "first_accumulation": "first accumulation in 2 years", "c4_new_2y_low": "new 2-year low (\"foreign\" level)",
    "c5_unrepaired_gap": "unrepaired gap-down into the low", "c6_group_at_ma": "group ratio at its Trend line from below",
    "c7_exhaustion": "down count 7-9 (exhaustion)", "gap_down_20d": "daily gap-down in the last 20 sessions",
    "down_count": "down count", "close_loc": "close location in the week's range", "upper_wick_rng": "upper wick share",
    "body_atr": "candle body (weekly ATR)", "range_atr": "week range (weekly ATR)",
    "above_sma40": "above the 40-week average", "sma40_slope_13w": "40-week average slope",
    "dist_sma40_atr": "distance to the 40-week average (ATR)", "depth_2y": "depth below the 2-year high",
    "ret_13w": "13-week return before", "ret_52w": "52-week return before", "vol_surge": "volume vs 20-week median",
    "rsi": "weekly RSI", "stage": "IFI stage", "dist_anchor_atr": "distance to the anchor (ATR)",
    "dist_line_atr": "distance to the Trend line (ATR)", "stop_pct": "stop distance %", "stop_atr": "stop distance (ATR)",
    "atr_pct": "volatility (weekly ATR %)", "f_signals_trigger": "Signals trigger paired",
    "f_ad_divergence": "A&D divergence paired", "f_matrix_divergence": "Matrix divergence paired",
    "f_down9": "down-9 paired", "f_accumulation_exit": "green accumulation bar paired",
    "n_types": "number of pairing signal types", "red_age": "weeks since the red bar", "flow_min": "A&D flow low",
    "group_state_code": "group state (ratio to SPY)", "sector_state_code": "sector state",
    "group_gate_open": "group bullish or basing", "breadth_acc": "group accumulation breadth",
    "breadth_stage2": "group stage-2 breadth", "group_dist_line": "group ratio vs its Trend line",
    "group_ret_13w": "group ratio 13-week change", "leader": "leader within its group",
    "spy_dd_52w": "SPY drawdown from its 52-week high", "spy_above_sma40": "SPY above its 40-week average",
    "spy_sma40_slope": "SPY 40-week average slope", "spy_ret_13w": "SPY 13-week return", "spy_ret_4w": "SPY 4-week return",
    "vix": "VIX", "vix_pct_52w": "VIX 52-week percentile", "vix_chg_4w": "VIX 4-week change",
    "vix_term": "VIX / VIX3M (backwardation > 1)", "yield10_chg_13w": "10-year yield 13-week change",
    "curve_10y_3m": "10y - 3m curve", "credit_13w": "credit (HYG/IEF) 13-week change",
    "copper_gold_13w": "copper/gold 13-week change", "equal_weight_13w": "equal weight vs SPY (13w)",
    "small_caps_13w": "small caps vs SPY (13w)", "usd_13w": "dollar 13-week change",
    "univ_red_share": "share of stocks printing a red accumulation bar", "univ_above_sma40": "share of stocks above 40w avg",
}
MACRO = {k for k in LABELS if k.startswith(("spy_", "vix", "yield", "curve", "credit", "copper", "equal", "small",
                                           "usd", "univ_"))}


def feature_columns(df: pd.DataFrame) -> list[str]:
    cols = [c for c in df.columns if c not in META and pd.api.types.is_numeric_dtype(df[c])]
    return [c for c in cols if df[c].notna().mean() >= 0.5 and df[c].nunique(dropna=True) > 1]


def _models(seed: int) -> dict:
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.impute import SimpleImputer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    return {
        "logistic": lambda: make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                                          LogisticRegression(C=0.05, max_iter=2000)),
        "boosted_trees": lambda: HistGradientBoostingClassifier(max_depth=3, learning_rate=0.04, max_iter=250,
                                                                min_samples_leaf=80, l2_regularization=1.0,
                                                                random_state=seed),
    }


def _brier(p, y):
    return float(np.mean((np.asarray(p) - np.asarray(y)) ** 2))


def _auc(p, y):
    from sklearn.metrics import roc_auc_score
    y = np.asarray(y)
    return float(roc_auc_score(y, p)) if 0 < y.sum() < len(y) else np.nan


def cluster_boot(df: pd.DataFrame, stat, n: int, seed: int, key: str = "week") -> tuple[float, float]:
    """90% CI of stat(df) resampling whole weeks (events in the same week share the market)."""
    rng = np.random.default_rng(seed)
    groups = [g.index.to_numpy() for _, g in df.groupby(key)]
    vals = []
    for _ in range(n):
        pick = rng.integers(0, len(groups), len(groups))
        idx = np.concatenate([groups[j] for j in pick])
        v = stat(df.loc[idx])
        if v == v:
            vals.append(v)
    return (float(np.percentile(vals, 5)), float(np.percentile(vals, 95))) if vals else (np.nan, np.nan)


def walk_forward(ev: pd.DataFrame, cols: list[str], cfg: dict, log=print) -> tuple[pd.DataFrame, dict]:
    """Out-of-sample predictions for each test year from `first_test_year`. ev: resolved, traded events only."""
    L = cfg["learn"]
    mk = _models(L["seed"])
    years = sorted(y for y in ev["week"].dt.year.unique() if y >= L["first_test_year"])
    preds = []
    for y in years:
        start = pd.Timestamp(f"{y}-01-01")
        tr = ev[pd.to_datetime(ev["resolved_week"]) < start]
        te = ev[(ev["week"] >= start) & (ev["week"] < pd.Timestamp(f"{y + 1}-01-01"))]
        if len(tr) < L["min_train_events"] or te.empty or tr["label"].nunique() < 2:
            continue
        p = {"base_rate": np.full(len(te), tr["label"].mean())}
        for name, f in mk.items():
            m = f()
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                m.fit(tr[cols], tr["label"].astype(int))
                p[name] = m.predict_proba(te[cols])[:, 1]
        preds.append(pd.DataFrame({"idx": te.index, "year": y, **p}))
        log(f"  walk-forward {y}: train {len(tr)}, test {len(te)}")
    if not preds:
        return pd.DataFrame(), {}
    wf = pd.concat(preds, ignore_index=True).set_index("idx")
    wf["label"] = ev.loc[wf.index, "label"].astype(int)
    wf["week"] = ev.loc[wf.index, "week"]
    last = sorted(wf["year"].unique())[-L["eval_years"]:]
    evl = wf[wf["year"].isin(last)]
    summ = {"eval_years": [int(v) for v in last], "n_eval": int(len(evl)), "base_rate_eval": float(evl["label"].mean()),
            "models": {}}
    b0 = _brier(evl["base_rate"], evl["label"])
    for name in mk:
        sk = 1 - _brier(evl[name], evl["label"]) / b0
        lo, hi = cluster_boot(evl, lambda d, n=name: _auc(d[n], d["label"]), L["bootstrap"], L["seed"])
        q = evl[name].rank(pct=True)
        top = evl.loc[q >= 0.8, "label"].mean()
        bot = evl.loc[q <= 0.2, "label"].mean()
        halves = [1 - _brier(h[name], h["label"]) / _brier(h["base_rate"], h["label"])
                  for h in (evl[evl["year"] <= np.median(last)], evl[evl["year"] > np.median(last)]) if len(h)]
        summ["models"][name] = {"brier_skill": float(sk), "auc": _auc(evl[name], evl["label"]), "auc_ci90": [lo, hi],
                                "top_quintile_rate": float(top), "bottom_quintile_rate": float(bot),
                                "skill_by_half": [float(v) for v in halves]}
    champ = max(summ["models"], key=lambda k: summ["models"][k]["brier_skill"])
    cm = summ["models"][champ]
    g = L["gate"]
    summ["champion"] = champ
    summ["trusted"] = bool(cm["brier_skill"] > g["brier_skill_min"] and cm["auc_ci90"][0] > g["auc_ci_low_min"])
    return wf, summ


def fit_final(ev: pd.DataFrame, cols: list[str], wf: pd.DataFrame, champ: str, cfg: dict):
    """Champion and logistic (for explanations) fitted on every resolved outcome; isotonic calibration from the
    champion's walk-forward predictions."""
    from sklearn.isotonic import IsotonicRegression

    mk = _models(cfg["learn"]["seed"])
    fitted = {}
    for name in {champ, "logistic"}:
        m = mk[name]()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m.fit(ev[cols], ev["label"].astype(int))
        fitted[name] = m
    iso = IsotonicRegression(out_of_bounds="clip", y_min=0.0, y_max=1.0)
    iso.fit(wf[champ].to_numpy(), wf["label"].to_numpy())
    return fitted, iso


def explain(logit, X: pd.DataFrame, cols: list[str], k: int = 3) -> list[dict]:
    """Per row: the features pushing the logistic score up and down most (coefficient x standardized value)."""
    imp, sc, lr = logit.steps[0][1], logit.steps[1][1], logit.steps[2][1]
    z = sc.transform(imp.transform(X[cols]))
    contrib = z * lr.coef_[0]
    out = []
    for row in contrib:
        order = np.argsort(row)
        ups = [(cols[j], row[j]) for j in order[::-1][:k] if row[j] > 0.05]
        dns = [(cols[j], row[j]) for j in order[:k] if row[j] < -0.05]
        out.append({"for": [LABELS.get(c, c) for c, _ in ups], "against": [LABELS.get(c, c) for c, _ in dns]})
    return out


def coefficients(logit, cols: list[str]) -> pd.DataFrame:
    lr = logit.steps[2][1]
    d = pd.DataFrame({"feature": cols, "label": [LABELS.get(c, c) for c in cols], "coef_per_sd": lr.coef_[0]})
    d["kind"] = ["macro" if c in MACRO else "chart" for c in cols]
    return d.reindex(d["coef_per_sd"].abs().sort_values(ascending=False).index).reset_index(drop=True)


def model_version(cfg: dict, cols: list[str]) -> str:
    blob = json.dumps({"outcome": cfg["outcome"], "events": cfg["events"], "learn": cfg["learn"], "cols": cols},
                      sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:12]
