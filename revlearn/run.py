"""IFI reversal learner: one run per completed week (Saturday, after the weekly scan).

  python -m revlearn.run [--out DIR] [--no-push]

1. Flags this week's accumulation events (the weekscan v1.1 arm: red A&D bar + a pairing signal) across the S&P 1500.
2. Rebuilds every past event with its chart-character and macro features and its outcome, where resolved.
3. Learns walk-forward which features go with a reversal up, checks whether that beats the base rate (trust gate),
   and scores this week's events with a calibrated probability and the reasons for and against.
4. Keeps a knowledge registry: conditions that look stable are frozen and then judged only on later events.
5. Logs every prediction before its outcome is known (predictions_log.csv) and scores the log as outcomes resolve.

Output (REVLEARN_OUT, default revlearn/_out): LATEST.md, weeks/<friday>/{CANDIDATES.md,candidates.csv}, events.csv.gz,
walkforward.json, knowledge.csv, coefficients.csv, registry.json, predictions_log.csv, live_scorecard.json, RUN.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from weekscan import marketdata as md
from weekscan import notify
from weekscan.run import CFG as WCFG
from weekscan.universe import fetch

from . import dataset, knowledge, learn, watchlist

ROOT = Path(__file__).resolve().parent
CFG = yaml.safe_load((ROOT / "config.yaml").read_text())


def out_dir(arg: str | None) -> Path:
    p = Path(arg or os.environ.get("REVLEARN_OUT") or ROOT / "_out").resolve()
    repo, own = ROOT.parent, (ROOT / "_out").resolve()
    if (repo in p.parents or p == repo) and not (p == own or own in p.parents):
        raise RuntimeError(f"output {p} is inside the repository outside revlearn/_out: refused (isolation)")
    p.mkdir(parents=True, exist_ok=True)
    return p


def load_embargo(cfg: dict) -> tuple[set[str], str]:
    path = os.environ.get(cfg["embargo"]["sets_file_env"], "")
    if not path or not Path(path).exists():
        raise RuntimeError("the R007 symbol-set file is needed to keep the T2 holdout (S3 + E) out of training; "
                           f"set {cfg['embargo']['sets_file_env']} (the workflow takes it from r007-results)")
    s = pd.read_csv(path)
    emb = set(s.loc[s["set"].isin(cfg["embargo"]["sets"]), "symbol"])
    return emb, f"embargo: {len(emb)} symbols of R007 sets {'+'.join(cfg['embargo']['sets'])} kept out of learning"


def _append_csv(f: Path, rows: list[dict]):
    if not rows:
        return
    new = not f.exists()
    cols = list(rows[0].keys())
    if not new:
        with f.open() as fh:
            cols = next(csv.reader(fh))
    with f.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerows(rows)


def score_ledger(out: Path, evs: pd.DataFrame) -> dict:
    """Score the frozen predictions against outcomes that have since resolved (live, out-of-sample by construction)."""
    f = out / "predictions_log.csv"
    if not f.exists():
        return {"logged": 0, "weeks": 0, "resolved": 0}
    log = pd.read_csv(f, parse_dates=["week"])
    o = evs[["symbol", "week", "label", "r", "resolved", "exit_reason"]].copy()
    m = log.merge(o, on=["symbol", "week"], how="left")
    done = m[(m["resolved"] == True) & m["label"].notna()]  # noqa: E712
    res = {"logged": int(len(log)), "weeks": int(log["week"].nunique()), "resolved": int(len(done))}
    if len(done):
        y, p, b = done["label"].astype(float), done["prob"].astype(float), done["base_rate"].astype(float)
        res.update(success_rate=float(y.mean()), mean_prob=float(p.mean()), mean_r=float(done["r"].mean()),
                   brier=float(((p - y) ** 2).mean()), brier_base=float(((b - y) ** 2).mean()))
        res["brier_skill"] = 1 - res["brier"] / res["brier_base"] if res["brier_base"] > 0 else None
        if len(done) >= 50 and 0 < y.sum() < len(y):
            from sklearn.metrics import roc_auc_score
            res["auc"] = float(roc_auc_score(y, p))
            q = p.rank(pct=True)
            res["top_third_rate"], res["bottom_third_rate"] = float(y[q >= 2 / 3].mean()), float(y[q <= 1 / 3].mean())
    return res


def fmt(v, spec=".2f", na="–"):
    return na if v is None or (isinstance(v, float) and v != v) else format(v, spec)


def run(out: Path, push: bool = True, now: datetime | None = None, universe: pd.DataFrame | None = None,
        daily: dict | None = None, embargo: set[str] | None = None, log=print) -> dict:
    now = now or datetime.now(timezone.utc)
    notes = []
    # 1. universe and data
    if universe is None:
        try:
            universe, fn = fetch(WCFG["universe"]["sources"])
            notes += fn
            if fn and (out / "universe.csv").exists():
                universe = pd.read_csv(out / "universe.csv")
                notes.append("used the saved constituent list because a source failed")
            else:
                universe.to_csv(out / "universe.csv", index=False)
        except Exception as e:
            if not (out / "universe.csv").exists():
                raise
            universe = pd.read_csv(out / "universe.csv")
            notes.append(f"constituent fetch failed ({type(e).__name__}); used the saved list")
    if embargo is None:
        embargo, note = load_embargo(CFG)
        notes.append(note)
    etfs = sorted(set(WCFG["sector_etfs"].values()) | set(WCFG["industry_etfs"].values()))
    missing = []
    if daily is None:
        tick = (sorted(set(universe["symbol"])) + etfs + [WCFG["benchmark"]] + sorted(set(CFG["macro"].values()))
                + [e["symbol"] for e in watchlist.load()])
        daily, missing = md.daily(sorted(set(tick)), CFG["history"])
    mm = [k for k, s in CFG["macro"].items() if s not in daily]
    if mm:
        notes.append("macro series missing (left blank): " + ", ".join(mm))
    # 2. events, features, outcomes
    evs, current, info = dataset.build(daily, universe, CFG, now, embargo, log=log)
    wk = str(current.date())
    log(f"events: {len(evs)} · current week {wk}")
    learnable = evs[~evs["embargoed"] & (evs["resolved"] == True) & evs["label"].notna()].copy()  # noqa: E712
    cand = evs[evs["week"] == current].copy()
    cols = learn.feature_columns(learnable)
    version = learn.model_version(CFG, cols)
    # 3. learn
    wf, summ = learn.walk_forward(learnable, cols, CFG, log=log)
    if wf.empty:
        raise RuntimeError("not enough resolved events to learn from")
    champ = summ["champion"]
    fitted, iso = learn.fit_final(learnable, cols, wf, champ, CFG)
    base_rate = float(learnable["label"].mean())
    coef = learn.coefficients(fitted["logistic"], cols)
    if len(cand):
        raw = fitted[champ].predict_proba(cand[cols])[:, 1]
        cand["raw"] = raw
        cand["prob"] = iso.predict(raw)
        ex = learn.explain(fitted["logistic"], cand, cols)
        cand["reasons_for"] = ["; ".join(e["for"]) for e in ex]
        cand["reasons_against"] = ["; ".join(e["against"]) for e in ex]
        cand = cand.sort_values("prob", ascending=False).reset_index(drop=True)
    # 4. knowledge
    disc = knowledge.evaluate(learnable, knowledge.conditions(learnable, cols), CFG)
    rf = out / "registry.json"
    reg = knowledge.update_registry(json.loads(rf.read_text()) if rf.exists() else {}, learnable, disc, wk, CFG)
    # 5. ledger: log this week's predictions once, before any outcome exists
    lf, wf_ = out / "predictions_log.csv", out / "ledger_weeks.txt"
    logged_weeks = set(wf_.read_text().split()) if wf_.exists() else set()
    new_rows = []
    if wk not in logged_weeks:
        new_rows = [{"week": wk, "symbol": r["symbol"], "model_version": version, "champion": champ,
                     "trusted": summ["trusted"], "prob": round(float(r["prob"]), 4), "base_rate": round(base_rate, 4),
                     "group_gate_open": int(r["group_gate_open"]), "embargoed": bool(r["embargoed"]),
                     "logged_utc": f"{now:%Y-%m-%d %H:%M}"} for _, r in cand.iterrows()]
        _append_csv(lf, new_rows)
        with wf_.open("a") as fh:
            fh.write(wk + "\n")
    else:
        notes.append(f"predictions for {wk} were already logged; the log was not changed")
    live = score_ledger(out, evs)
    wl = watchlist.check(daily, now)
    wl_hist = out / "watchlist_log.csv"
    done_w = set(pd.read_csv(wl_hist)["week"].astype(str)) if wl_hist.exists() else set()
    if wk not in done_w:
        _append_csv(wl_hist, [{"week": wk, "symbol": r["symbol"], "close": r.get("close"), "w": r.get("w", ""),
                               "detail": r.get("detail", ""), "bar_this_week": r.get("bar_this_week", ""),
                               "last_month_met": r.get("last_month_met", "")} for r in wl])
    # 6. outputs
    wdir = out / "weeks" / wk
    wdir.mkdir(parents=True, exist_ok=True)
    keep = [c for c in cand.columns if c not in ("label", "r", "ret", "mfe", "resolved", "resolved_week", "weeks_held")]
    cand[keep].to_csv(wdir / "candidates.csv", index=False)
    evs[~evs["embargoed"] | (evs["week"] >= pd.Timestamp(CFG["embargo"]["live_from"]))].to_csv(
        out / "events.csv.gz", index=False)
    disc.to_csv(out / "knowledge.csv", index=False)
    coef.to_csv(out / "coefficients.csv", index=False)
    rf.write_text(json.dumps(reg, indent=1))
    (out / "walkforward.json").write_text(json.dumps({"version": version, "features": cols, **summ}, indent=1,
                                                     default=float))
    (out / "live_scorecard.json").write_text(json.dumps(live, indent=1, default=float))
    text = report(wk, now, cand, summ, base_rate, learnable, disc, reg, coef, live, info, notes, missing, version, evs,
                  current, wl)
    (wdir / "CANDIDATES.md").write_text(text)
    (out / "LATEST.md").write_text(text)
    res = {"week": wk, "version": version, "events_total": int(len(evs)), "learnable": int(len(learnable)),
           "candidates": int(len(cand)), "champion": champ, "trusted": summ["trusted"],
           "brier_skill": summ["models"][champ]["brier_skill"], "auc": summ["models"][champ]["auc"],
           "frozen_findings": len(reg), "watchlist": [{k: r.get(k) for k in ("symbol", "w", "detail", "bar_this_week",
                                                                          "last_month_met")} for r in wl], "logged_now": len(new_rows), "week_was_logged": wk in logged_weeks, "live": live, "missing": missing, "notes": notes,
           "pushed": 0}
    if push and wk not in logged_weeks:
        top = cand.head(CFG["report"]["push_top"])
        trust = "trusted" if summ["trusted"] else "not yet beating base rate"
        title = f"IFI reversal learner {wk}: {len(cand)} accumulation flags · model {trust}"
        lines = [f"{k}. {r['symbol']} {r['prob']:.0%} ({r['group']} {r['group_state']}) stop {r['stop']:.2f}"
                 + (" · for: " + r["reasons_for"].split("; ")[0] if r["reasons_for"] else "")
                 for k, r in enumerate(top.to_dict("records"), 1)]
        lines.append(f"base rate {base_rate:.0%}")
        if wl:
            lines += ["", "Watchlist:"] + watchlist.push_lines(wl)
        repo = os.environ.get("GITHUB_REPOSITORY", "fairytrad888/ifi-lab")
        if not len(cand):
            lines = ["No accumulation events this week."] + lines[-len(wl) - 2:] if wl else ["No accumulation events this week."]
        res["push"] = notify.push(title, "\n".join(lines),
                                  f"https://github.com/{repo}/blob/revlearn-results/weeks/{wk}/CANDIDATES.md")
        res["pushed"] = len(top) if res["push"].startswith("push sent") else 0
    (out / "RUN.json").write_text(json.dumps(res, indent=1, default=str))
    return res


def report(wk, now, cand, summ, base_rate, learnable, disc, reg, coef, live, info, notes, missing, version, evs,
           current, wl=()) -> str:
    champ = summ["champion"]
    cm = summ["models"][champ]
    pct = lambda v: fmt(v * 100 if v is not None and v == v else None, ".0f") + "%"  # noqa: E731
    L = [f"# IFI reversal learner · week ending {wk}", "",
         f"_Run {now:%Y-%m-%d %H:%M} UTC · model {version} · {info['stocks']} stocks read · "
         f"{len(learnable)} resolved past events to learn from · missing data: {len(missing)}_", ""]
    L += [f"- {n}" for n in notes] + ([""] if notes else [])
    verdict = ("**Model trusted.** It beat the base rate out of sample on the last "
               f"{len(summ['eval_years'])} walk-forward years." if summ["trusted"] else
               "**Model not yet trusted.** Out of sample it does not clear the gate (Brier skill > 0 and AUC CI above "
               "0.5), so read the probabilities as a hypothesis ranking, not an edge.")
    L += ["## Verdict", "", verdict, "",
          f"- Reversal up = a weekly high reaches entry + {CFG['outcome']['target_r']:g}R before a weekly close below "
          f"the accumulation low, within {CFG['outcome']['horizon_weeks']} weeks. Base rate: **{pct(base_rate)}** "
          f"of {len(learnable)} past events.",
          f"- Champion: {champ}. Walk-forward {summ['eval_years'][0]}–{summ['eval_years'][-1]} "
          f"(n={summ['n_eval']}): Brier skill {fmt(cm['brier_skill'], '+.3f')}, AUC {fmt(cm['auc'], '.3f')} "
          f"(90% CI {fmt(cm['auc_ci90'][0], '.3f')}–{fmt(cm['auc_ci90'][1], '.3f')}), top-fifth success "
          f"{pct(cm['top_quintile_rate'])} vs bottom-fifth {pct(cm['bottom_quintile_rate'])}.",
          "- Every model: " + " · ".join(f"{k} skill {fmt(v['brier_skill'], '+.3f')} AUC {fmt(v['auc'], '.3f')}"
                                          for k, v in summ["models"].items()), ""]
    L += watchlist.report(list(wl))[1:] + ([""] if wl else [])
    L += [f"## This week's accumulation flags ({len(cand)})", ""]
    if len(cand):
        L += ["| # | stock | P(reversal) | group | close | stop (window low) | for | against | tags |",
              "|---|---|---|---|---|---|---|---|---|"]
        for k, r in enumerate(cand.head(CFG["report"]["top"]).to_dict("records"), 1):
            tags = " ".join(t for t, on in (("gate open", r["group_gate_open"]), ("holdout symbol", r["embargoed"]),
                                            ("2y low", r.get("c4_new_2y_low") == 1),
                                            ("held before", r.get("c3_prior_held") == 1)) if on)
            L.append(f"| {k} | {r['symbol']} | {r['prob']:.0%} | {r['group']} ({r['group_state']}) | {r['close']:.2f} | "
                     f"{r['stop']:.2f} ({(r['close'] - r['stop']) / r['close']:.0%}) | {r['reasons_for']} | "
                     f"{r['reasons_against']} | {tags} |")
        if len(cand) > CFG["report"]["top"]:
            L.append(f"\n_+{len(cand) - CFG['report']['top']} more in candidates.csv_")
    else:
        L.append("No accumulation events this week.")
    # macro landscape now
    mcols = [c for c in learn.MACRO if c in learnable.columns and learnable[c].notna().any()]
    if mcols:
        L += ["", "## Macro landscape this week", "",
              "| measure | now | percentile vs past events | model weight (per SD) |", "|---|---|---|---|"]
        cw = coef.set_index("feature")["coef_per_sd"]
        for c in sorted(mcols, key=lambda c: -abs(cw.get(c, 0))):
            now_v = info["macro_now"].get(c, np.nan)
            pctl = (learnable[c] < now_v).mean() if now_v == now_v else np.nan
            L.append(f"| {learn.LABELS.get(c, c)} | {fmt(now_v, '.3g')} | {pct(pctl)} | {fmt(cw.get(c), '+.3f')} |")
    # what it has learned
    L += ["", "## What it has learned (discovery, all resolved events)", "",
          "One condition vs the rest. Stable = gap ≥ "
          f"{CFG['knowledge']['min_lift_pp']:g} pts, week-cluster 90% CI excludes 0, same sign in both halves, each "
          f"side ≥ {CFG['knowledge']['min_share']:.0%}. With ~{len(disc)} conditions some pass by luck: only the forward "
          "record below can confirm.", "",
          "| condition | kind | n on | success on | rest | gap (pts) | 90% CI | halves | stable |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in disc.head(20).to_dict("records") if len(disc) else []:
        L.append(f"| {r['text']} | {r['kind']} | {r['n_on']} | {pct(r['rate_on'])} | {pct(r['rate_off'])} | "
                 f"{r['gap_pp']:+.1f} | {r['ci90_lo_pp']:+.1f} to {r['ci90_hi_pp']:+.1f} | "
                 f"{r['half1_pp']:+.1f} / {r['half2_pp']:+.1f} | {'yes' if r['stable'] else ''} |")
    L += ["", "## Frozen findings and their forward record", ""]
    if reg:
        L += ["| condition | direction | frozen | discovery gap | forward n | forward gap | p (one-sided) | status |",
              "|---|---|---|---|---|---|---|---|"]
        for v in sorted(reg.values(), key=lambda v: (v["status"] != "confirmed", v["frozen_week"])):
            L.append(f"| {v['text']} | {'more' if v['direction'] > 0 else 'fewer'} reversals | {v['frozen_week']} | "
                     f"{v['discovery_gap_pp']:+.1f} | {v['forward_n']} | {fmt(v['forward_gap_pp'], '+.1f')} | "
                     f"{fmt(v['forward_p'], '.3f')} | {v['status']} |")
    else:
        L.append("None yet.")
    L += ["", "## Strongest model weights (logistic, per standard deviation)", "",
          "| feature | kind | weight |", "|---|---|---|"]
    L += [f"| {r['label']} | {r['kind']} | {r['coef_per_sd']:+.3f} |" for r in coef.head(12).to_dict("records")]
    L += ["", "## Live record (predictions logged before their outcomes)", ""]
    if live.get("resolved"):
        L.append(f"{live['resolved']} of {live['logged']} logged predictions resolved: success {pct(live['success_rate'])} "
                 f"vs mean predicted {pct(live['mean_prob'])}; Brier skill vs base rate {fmt(live.get('brier_skill'), '+.3f')}; "
                 f"AUC {fmt(live.get('auc'), '.3f')} (shown from 50 resolved); mean R {fmt(live.get('mean_r'), '+.2f')}.")
    else:
        L.append(f"{live.get('logged', 0)} predictions logged; none resolved yet (each takes up to "
                 f"{CFG['outcome']['horizon_weeks']} weeks).")
    L += ["", "_Selection aid, not advice. Past events use today's S&P 1500 members (survivorship), and the history was "
              "already used by earlier IFI tests, so walk-forward numbers are hypothesis-grade. The live record is the "
              "test that counts. R007 sets S3 and E are held out of all learning until T2 is done._"]
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="revlearn")
    ap.add_argument("--out")
    ap.add_argument("--no-push", action="store_true")
    a = ap.parse_args(argv)
    res = run(out_dir(a.out), push=not a.no_push)
    print(json.dumps(res, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
