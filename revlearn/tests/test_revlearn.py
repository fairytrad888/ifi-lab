"""Reversal learner tests (synthetic data only, no downloads). Run from the repo root:
python revlearn/tests/test_revlearn.py"""
from __future__ import annotations

import json
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2]))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from weekscan import scan  # noqa: E402
from weekscan.marketdata import weekly  # noqa: E402
from revlearn import events as ev  # noqa: E402
from revlearn import features as ft  # noqa: E402
from revlearn import learn  # noqa: E402
from revlearn import run as R  # noqa: E402
from revlearn import watchlist as WL  # noqa: E402

TMP = Path(tempfile.mkdtemp(prefix="revlearn_test_"))
WC = R.WCFG


def _walk(n, seed, start=50.0):
    """Daily bars with trending and crashing regimes, so accumulation events occur."""
    rng = np.random.default_rng(seed)
    drift = np.repeat(rng.choice([0.0015, -0.002, 0.0002], size=n // 60 + 1, p=[0.4, 0.3, 0.3]), 60)[:n]
    r = drift + rng.normal(0, 0.02, n)
    c = start * np.exp(np.cumsum(r))
    o = c * np.exp(rng.normal(0, 0.006, n))
    h = np.maximum(o, c) * np.exp(np.abs(rng.normal(0, 0.01, n)))
    lo = np.minimum(o, c) * np.exp(-np.abs(rng.normal(0, 0.01, n)))
    idx = pd.bdate_range("2006-01-02", periods=n)
    return pd.DataFrame({"open": o, "high": h, "low": lo, "close": c, "volume": rng.integers(2e6, 9e6, n) * 1.0},
                        index=idx)


N_DAYS = 5100


def _data(n_stocks=120):
    secs = ["Information Technology", "Health Care", "Financials", "Energy"]
    u = pd.DataFrame({"symbol": [f"S{k:02d}" for k in range(n_stocks)], "name": "", "index": "sp500",
                      "sector": [secs[k % 4] for k in range(n_stocks)], "sub_industry": ""})
    daily = {s: _walk(N_DAYS, 100 + k) for k, s in enumerate(u["symbol"])}
    for k, e in enumerate(sorted(set(WC["sector_etfs"].values()) | {"SPY"})):
        daily[e] = _walk(N_DAYS, 900 + k, 100.0)
    daily["^VIX"] = _walk(N_DAYS, 999, 20.0)
    return u, daily


def t_isolation():
    bad = []
    for f in (HERE.parents[1]).rglob("*.py"):
        for n, line in enumerate(f.read_text().splitlines(), 1):
            if re.match(r"^\s*(from|import)\s+(ifi|research|eyelab|r007)(\.|\s|$)", line):
                bad.append(f"{f.name}:{n}")
    assert not bad, bad
    try:
        R.out_dir(str(HERE.parents[2] / "logs"))
        raise AssertionError("output inside the repository accepted")
    except RuntimeError:
        pass
    print("isolation ok: imports weekscan only (no ifi / research / eyelab / r007); output path guarded")


def t_events_match_weekscan():
    d = _walk(N_DAYS, 7)
    w = weekly(d, datetime(2026, 1, 1, tzinfo=timezone.utc))
    x = scan.read_weekly(w)
    E = R.CFG["events"]
    r = ev.records(x, E["window_weeks"], E["pair_signals"])
    mine = [r.index[i] for i in ev.replay(r, pd.Series(True, index=r.index), WC["arm_weeks"], 0, 1)]
    state, live = {}, []
    for wk in r.index:
        rec = scan.week_records({"S": x}, wk, E["window_weeks"], E["pair_signals"])
        state, _, evs = scan.step(state, wk, rec, {"S": "G"}, {"G": "neutral"}, {"S"}, WC)
        live += [wk for e in evs if e["event"].startswith("armed")]
    assert mine == live and len(live) > 3, (len(mine), len(live))
    print(f"events ok: {len(live)} arms identical to weekscan.scan.step week by week")


def t_truncation():
    d = _walk(N_DAYS, 11)
    full_now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    w = weekly(d, full_now)
    x = scan.read_weekly(w)
    E = R.CFG["events"]
    r = ev.records(x, E["window_weeks"], E["pair_signals"])
    full = ft.stock_frame(x, r, d)
    rng = np.random.default_rng(3)
    cuts = sorted(rng.choice(np.arange(200, len(w) - 20), 12, replace=False))
    for i in cuts:
        wk = w.index[i]
        now = datetime.combine((wk + pd.Timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
        dt = d[d.index <= wk]
        wt = weekly(dt, now)
        xt = scan.read_weekly(wt)
        rt = ev.records(xt, E["window_weeks"], E["pair_signals"])
        ftr = ft.stock_frame(xt, rt, dt)
        a, b = full.loc[wk], ftr.loc[wk]
        diff = [c for c in full.columns if not (np.isclose(a[c], b[c], equal_nan=True))]
        assert not diff, (wk, diff)
    print(f"truncation ok: all {full.shape[1]} chart features identical with later bars deleted at {len(cuts)} cut weeks")


def t_outcome():
    oc = dict(R.CFG["outcome"], cost_per_side=0.0)
    idx = pd.date_range("2020-01-03", periods=6, freq="W-FRI")

    def wk(rows):
        return pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=idx[:len(rows)])
    base = [(10, 10, 9, 10)]
    o = ev.outcome(wk(base + [(10, 10.5, 9.8, 10.2), (10.2, 12.5, 10, 12)]), 0, 9.0, 0.5, oc)
    assert o["label"] == 1 and o["weeks_held"] == 2 and np.isclose(o["r"], 2.0), o           # target 10 + 2x1
    o = ev.outcome(wk(base + [(10, 12.5, 8.5, 8.8)]), 0, 9.0, 0.5, oc)
    assert o["label"] == 0 and o["exit_reason"].startswith("stop"), o                           # both -> stop
    o = ev.outcome(wk(base + [(10, 10.4, 9.6, 10.1)]), 0, 9.0, 2.0, oc)
    assert not o["resolved"] and o["exit_reason"] == "open", o                                  # still running
    o = ev.outcome(wk(base + [(8.9, 9.5, 8.5, 9.2)]), 0, 9.0, 0.5, oc)
    assert o["resolved"] and np.isnan(o["label"]), o                                            # gapped below
    o = ev.outcome(wk(base), 0, 9.0, 0.5, oc)
    assert o["exit_reason"] == "pending entry", o
    o = ev.outcome(wk(base + [(10, 10.5, 9.8, 10.2)]), 0, 9.9, 1.0, oc)
    assert not o["resolved"], o                                                                 # risk floored at 1 ATR
    print("outcome ok: target, same-week stop wins, open, gap below the stop, pending, ATR risk floor")


def t_end_to_end():
    u, daily = _data()
    emb = {"S00", "S01", "S02", "S03", "S04", "S05"}
    R.CFG["learn"].update(min_train_events=60, first_test_year=2016, eval_years=4, bootstrap=60)
    R.CFG["knowledge"]["confirm_min_forward"] = 5
    out = TMP / "out"
    out.mkdir()
    last = daily["SPY"].index[-1]
    now1 = datetime.combine((last - pd.Timedelta(days=200)).date(), datetime.min.time(), tzinfo=timezone.utc)
    cut = pd.Timestamp(now1.date())
    R.CFG["embargo"]["live_from"] = str((cut - pd.Timedelta(days=60)).date())
    d1 = {s: v[v.index < cut] for s, v in daily.items()}
    r1 = R.run(out, push=False, now=now1, universe=u, daily=d1, embargo=emb, log=lambda *a: None)
    evs = pd.read_csv(out / "events.csv.gz", parse_dates=["week"])
    assert not (evs["embargoed"] & (evs["week"] < pd.Timestamp(R.CFG["embargo"]["live_from"]))).any()
    assert r1["learnable"] > 100 and (out / "LATEST.md").exists()
    wf = json.loads((out / "walkforward.json").read_text())
    assert wf["champion"] in wf["models"] and isinstance(wf["trusted"], bool)
    lf = out / "predictions_log.csv"
    n1 = len(pd.read_csv(lf)) if lf.exists() else 0
    r1b = R.run(out, push=False, now=now1, universe=u, daily=d1, embargo=emb, log=lambda *a: None)
    assert r1b["logged_now"] == 0 and r1b["week_was_logged"] and (len(pd.read_csv(lf)) if lf.exists() else 0) == n1
    reg1 = json.loads((out / "registry.json").read_text())
    now2 = datetime.combine((last + pd.Timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
    r2 = R.run(out, push=False, now=now2, universe=u, daily=daily, embargo=emb, log=lambda *a: None)
    reg2 = json.loads((out / "registry.json").read_text())
    for k, v in reg1.items():                                            # frozen definitions never change
        assert all(reg2[k][f] == v[f] for f in ("feature", "op", "value", "direction", "frozen_week")), k
    live = json.loads((out / "live_scorecard.json").read_text())
    assert n1 == 0 or live["resolved"] >= 1, live                       # run-1 predictions get scored later
    print(f"end to end ok: {r1['events_total']} events, {r1['learnable']} learnable, holdout symbols kept out, "
          f"champion {r1['champion']} (trusted {r1['trusted']}); same week again logs nothing; "
          f"{len(reg1)} findings frozen and unchanged a run later; live log {live['logged']} logged, "
          f"{live['resolved']} resolved")


def t_watchlist():
    # weekly path (close; bar = close +/- 0.5): fall to a low, bounce, higher low, turn up, close above the peak
    closes = [20, 19, 18, 17, 16, 15, 14, 13, 12, 10.5, 12, 13.5, 13, 12, 11.5, 12.6, 13.2, 14.2]
    idx = pd.date_range("2026-08-07", periods=len(closes), freq="W-FRI")
    c = np.array(closes, float)
    w = pd.DataFrame({"open": c + 0.2, "high": c + 0.5, "low": c - 0.5, "close": c, "volume": 1e6}, index=idx)
    w.loc[idx[10], "open"] = 11.0                                     # a green week after the low
    start = idx[6]

    def at(k):
        return WL.w_status(w.iloc[:k + 1], start, stop=9.0)["w"]
    expect = {9: "new low", 10: "bounce", 11: "bounce", 13: "higher low forming", 14: "higher low forming",
              15: "higher low confirmed", 16: "higher low confirmed", 17: "W complete"}
    got = {k: at(k) for k in expect}
    assert got == expect, got
    w2 = w.copy()
    w2.loc[idx[-1], "close"] = 8.5
    assert WL.w_status(w2, start, stop=9.0)["w"] == "invalidated"
    w.loc[idx[16], "open"], w.loc[idx[17], "open"] = 12.7, 13.3     # green weeks
    c1 = WL.confirm_week(w, idx[16], 9.0)
    c2 = WL.confirm_week(w, idx[17], 9.0)
    c3 = WL.confirm_week(w, idx[12], 9.0)
    c0 = WL.confirm_week(w.iloc[:15], idx[16], 9.0)
    assert (c0["confirm"], c3["confirm"]) == ("pending", "not confirmed"), (c0, c3)
    assert c1["confirm"].startswith("confirmed") and c2["confirm"] == "confirmed (strong)", (c1, c2)
    w.loc[idx[16], "volume"] = 0.5e6
    assert WL.confirm_week(w, idx[16], 9.0, 1.0)["confirm"] == "not confirmed"            # green but light volume
    assert WL.confirm_week(w, idx[17], 9.0, 1.0)["confirm"].startswith("confirmed")
    assert WL.confirm_week(w, idx[17], 9.0, None, 2e6)["confirm"] == "not confirmed"       # 1M < 2M shares
    assert WL.confirm_week(w, idx[17], 9.0, None, 1e6, 14.5)["confirm"] == "not confirmed"  # 14.2 not above 14.5
    assert WL.confirm_week(w, idx[17], 9.0, None, 1e6, 14.0)["confirm"].startswith("confirmed")
    w.loc[idx[12], "open"] = 12.5                                       # green, but below the prior close
    assert WL.confirm_week(w, idx[12], 9.0)["confirm"] == "not confirmed"
    assert WL.confirm_week(w, idx[12], 9.0, vs_prior=False)["confirm"].startswith("confirmed")
    cfg = WL.load()
    assert {e["symbol"] for e in cfg} >= {"CTVA", "QDEL", "STRA"} and all("w_defend" in e["checks"] for e in cfg
                                                                         if e["symbol"] in ("CTVA", "QDEL", "STRA"))
    print("watchlist ok: W ladder new low → bounce → higher low forming → confirmed → complete; close below the "
          "stop invalidates; CTVA, QDEL, STRA carry the W check")


def t_ledger():
    out = TMP / "ledger"
    out.mkdir()
    wk = pd.Timestamp("2026-12-11")
    R._append_csv(out / "predictions_log.csv", [
        {"week": str(wk.date()), "symbol": s, "model_version": "x", "champion": "logistic", "trusted": False,
         "prob": p, "base_rate": 0.3, "group_gate_open": 1, "embargoed": False, "logged_utc": ""}
        for s, p in (("A", 0.6), ("B", 0.2), ("C", 0.4))])
    evs = pd.DataFrame({"symbol": ["A", "B", "C"], "week": [wk] * 3, "label": [1.0, 0.0, np.nan],
                        "r": [2.0, -1.0, np.nan], "resolved": [True, True, False], "exit_reason": ["", "", "open"]})
    live = R.score_ledger(out, evs)
    assert live["logged"] == 3 and live["resolved"] == 2 and np.isclose(live["brier"], (0.16 + 0.04) / 2)
    assert np.isclose(live["brier_base"], (0.49 + 0.09) / 2) and live["brier_skill"] > 0
    print("ledger ok: logged probabilities scored only once their outcome resolves; Brier vs the logged base rate")


def t_walk_forward_no_peeking():
    rng = np.random.default_rng(5)
    n = 900
    wk = pd.Timestamp("2008-01-04") + pd.to_timedelta(np.sort(rng.integers(0, 52 * 17, n)) * 7, unit="D")
    df = pd.DataFrame({"week": wk, "a": rng.normal(size=n), "b": rng.normal(size=n)})
    df["label"] = (rng.random(n) < 1 / (1 + np.exp(-df["a"]))).astype(float)
    df["resolved_week"] = df["week"] + pd.to_timedelta(rng.integers(1, 14, n) * 7, unit="D")
    cfg = {"learn": dict(R.CFG["learn"], first_test_year=2014, min_train_events=100, bootstrap=50)}
    seen = []
    orig = learn._models

    def spy(seed):
        ms = orig(seed)

        class Wrap:
            def __init__(self, f):
                self.m = f()

            def fit(self, X, y):
                seen.append(X.index)
                return self.m.fit(X, y)

            def predict_proba(self, X):
                return self.m.predict_proba(X)
        return {k: (lambda f=f: Wrap(f)) for k, f in ms.items()}
    learn._models = spy
    try:
        wf, summ = learn.walk_forward(df, ["a", "b"], cfg, log=lambda *a: None)
    finally:
        learn._models = orig
    years = sorted(wf["year"].unique())
    for y, idx in zip(np.repeat(years, 2), seen):
        assert (df.loc[idx, "resolved_week"] < pd.Timestamp(f"{y}-01-01")).all()
    assert summ["models"]["logistic"]["auc"] > 0.6
    print(f"walk-forward ok: {len(years)} test years, every training row resolved before its test year; "
          f"a planted effect is found (AUC {summ['models']['logistic']['auc']:.2f})")


if __name__ == "__main__":
    t_isolation()
    t_events_match_weekscan()
    t_truncation()
    t_outcome()
    t_ledger()
    t_watchlist()
    t_walk_forward_no_peeking()
    t_end_to_end()
    print("all revlearn tests passed")
