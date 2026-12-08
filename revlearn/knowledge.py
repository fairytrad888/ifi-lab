"""What the learner has found: single conditions that go with more (or fewer) reversals, and their forward record.

Each condition is one feature against the rest: a flag that is on, or a numeric feature in its low or high third.
Discovery stats use every resolved event so far. A condition is "stable" in discovery when:
  - the success-rate gap is at least `min_lift_pp` points,
  - the week-cluster bootstrap 90% CI of the gap excludes 0,
  - the gap has the same sign in both halves of the history, and
  - each side holds at least `min_share` of the events (the T2 Part B advance rules).
With ~150 conditions some will pass by luck. So a stable condition is FROZEN (definition, cut point, direction, date)
in registry.json, and from then on it is judged only on events after its freeze date. It is "confirmed" once it has
`confirm_min_forward` forward events and a one-sided p < 0.05 in its frozen direction. Discovery never confirms.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

from .learn import LABELS, MACRO


def conditions(ev: pd.DataFrame, cols: list[str]) -> list[dict]:
    out = []
    for c in cols:
        v = ev[c].dropna()
        if v.empty:
            continue
        name = LABELS.get(c, c)
        if set(np.unique(v)) <= {0, 1}:
            out.append({"id": f"{c}==1", "feature": c, "op": "==", "value": 1.0, "text": name})
            continue
        q1, q2 = np.quantile(v, [1 / 3, 2 / 3])
        if q1 < q2:
            out.append({"id": f"{c}<={q1:.4g}", "feature": c, "op": "<=", "value": float(q1),
                        "text": f"{name}: low third (≤ {q1:.3g})"})
            out.append({"id": f"{c}>={q2:.4g}", "feature": c, "op": ">=", "value": float(q2),
                        "text": f"{name}: high third (≥ {q2:.3g})"})
    return out


def mask(ev: pd.DataFrame, cond: dict) -> tuple[np.ndarray, np.ndarray]:
    v = ev[cond["feature"]].to_numpy(dtype=float)
    known = ~np.isnan(v)
    on = (v == cond["value"]) if cond["op"] == "==" else (v <= cond["value"]) if cond["op"] == "<=" else (v >= cond["value"])
    return on & known, ~on & known


def _week_sums(ev: pd.DataFrame, on: np.ndarray, off: np.ndarray, wk_codes: np.ndarray, n_w: int) -> np.ndarray:
    y = ev["label"].to_numpy(dtype=float)
    S = np.zeros((n_w, 4))
    np.add.at(S[:, 0], wk_codes, on.astype(float))
    np.add.at(S[:, 1], wk_codes, (on * y))
    np.add.at(S[:, 2], wk_codes, off.astype(float))
    np.add.at(S[:, 3], wk_codes, (off * y))
    return S


def _gap(S: np.ndarray) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return S[..., 1] / S[..., 0] - S[..., 3] / S[..., 2]


def evaluate(ev: pd.DataFrame, conds: list[dict], cfg: dict) -> pd.DataFrame:
    """Discovery table over `ev` (resolved, traded events)."""
    K = cfg["knowledge"]
    L = cfg["learn"]
    codes, uniq = pd.factorize(ev["week"])
    n_w = len(uniq)
    rng = np.random.default_rng(L["seed"])
    W = rng.multinomial(n_w, np.full(n_w, 1 / n_w), size=L["bootstrap"]).astype(float)   # week resampling weights
    mid = ev["week"].sort_values().iloc[len(ev) // 2]
    h1 = (ev["week"] < mid).to_numpy()
    rows = []
    for c in conds:
        on, off = mask(ev, c)
        n_on, n_off = int(on.sum()), int(off.sum())
        if n_on < 20 or n_off < 20:
            continue
        S = _week_sums(ev, on, off, codes, n_w)
        tot = S.sum(axis=0)
        gap = float(_gap(tot))
        boot = _gap(W @ S)
        lo, hi = np.nanpercentile(boot, [5, 95])
        halves = []
        for hm in (h1, ~h1):
            Sh = _week_sums(ev[hm], on[hm], off[hm], codes[hm], n_w).sum(axis=0)
            halves.append(float(_gap(Sh)))
        share = n_on / (n_on + n_off)
        stable = (abs(gap) * 100 >= K["min_lift_pp"] and (lo > 0 or hi < 0)
                  and all(np.sign(h) == np.sign(gap) for h in halves) and K["min_share"] <= share <= 1 - K["min_share"])
        rows.append({**c, "kind": "macro" if c["feature"] in MACRO else "chart", "n_on": n_on, "n_off": n_off,
                     "share_on": share, "rate_on": tot[1] / tot[0], "rate_off": tot[3] / tot[2], "gap_pp": gap * 100,
                     "ci90_lo_pp": lo * 100, "ci90_hi_pp": hi * 100, "half1_pp": halves[0] * 100,
                     "half2_pp": halves[1] * 100, "stable": bool(stable)})
    d = pd.DataFrame(rows)
    return d.sort_values("gap_pp", key=lambda s: -s.abs()).reset_index(drop=True) if len(d) else d


def _one_sided_p(k1, n1, k0, n0, direction: int) -> float:
    if min(n1, n0) == 0:
        return float("nan")
    p1, p0 = k1 / n1, k0 / n0
    p = (k1 + k0) / (n1 + n0)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n0)) if 0 < p < 1 else float("nan")
    if not se == se or se == 0:
        return float("nan")
    z = direction * (p1 - p0) / se
    return 0.5 * math.erfc(z / math.sqrt(2))


def update_registry(reg: dict, ev: pd.DataFrame, disc: pd.DataFrame, current_week: str, cfg: dict,
                    max_new: int = 10) -> dict:
    """Freeze newly stable conditions; refresh every frozen condition's forward record (events after its freeze)."""
    K = cfg["knowledge"]
    reg = {k: dict(v) for k, v in (reg or {}).items()}
    frozen_features = {v["feature"] for v in reg.values()}
    if len(disc):
        new = disc[disc["stable"] & ~disc["id"].isin(reg.keys())]
        for _, r in new.head(max_new).iterrows():
            if r["feature"] in frozen_features:
                continue                                   # one frozen condition per feature
            frozen_features.add(r["feature"])
            reg[r["id"]] = {"id": r["id"], "feature": r["feature"], "op": r["op"], "value": r["value"],
                            "text": r["text"], "kind": r["kind"], "direction": int(np.sign(r["gap_pp"])),
                            "frozen_week": current_week, "discovery_gap_pp": round(float(r["gap_pp"]), 2),
                            "discovery_ci90_pp": [round(float(r["ci90_lo_pp"]), 2), round(float(r["ci90_hi_pp"]), 2)],
                            "discovery_n": int(r["n_on"] + r["n_off"])}
    for k, v in reg.items():
        fw = ev[ev["week"] > pd.Timestamp(v["frozen_week"])]
        on, off = mask(fw, v) if len(fw) else (np.array([], bool), np.array([], bool))
        y = fw["label"].to_numpy(dtype=float) if len(fw) else np.array([])
        n1, n0 = int(on.sum()), int(off.sum())
        k1, k0 = float((y * on).sum()), float((y * off).sum())
        gap = (k1 / n1 - k0 / n0) * 100 if n1 and n0 else float("nan")
        p = _one_sided_p(k1, n1, k0, n0, v["direction"])
        n = n1 + n0
        if n < K["confirm_min_forward"]:
            status = f"tracking ({n}/{K['confirm_min_forward']} forward events)"
        elif p == p and p < 0.05:
            status = "confirmed"
        elif gap == gap and np.sign(gap) != v["direction"]:
            status = "reversed"
        else:
            status = "not confirmed"
        v.update({"forward_n": n, "forward_gap_pp": None if gap != gap else round(gap, 2),
                  "forward_p": None if p != p else round(p, 4), "status": status})
    return reg
