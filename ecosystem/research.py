#!/usr/bin/env python3
"""Files the nightly research (early calls and causes) after plain checks. No paid service, no key, no network use.
The research itself is done by the evening Claude task with web search, and optionally by Grok's free scheduled automation.
  python -m ecosystem.research brief --out DIR                              what to look into tonight
  python -m ecosystem.research log --out DIR --by claude --job A --file a.json
Job A rows: symbol, scope, theme, others, direction, sign, source_date, source_url, checked   -> early_calls.csv
Job B rows: symbol, cause, lasting, scope, why, source_date, source_url, checked              -> cause_labels.csv
checked = yes when the page was opened and says what the row claims; no = it does not; unreachable = could not be opened.
Rows are added once and never edited."""
import argparse, json, re, time
from datetime import timedelta
from pathlib import Path
import pandas as pd
from ecosystem.engine import HERE, expected_session, rank_days
CAUSES = ["EARNINGS", "DEAL", "ANALYST", "POLICY", "THEME", "OWNERSHIP", "NONE FOUND"]
A_COLS = "day by symbol scope direction sign source_date source_url theme others checked".split()
B_COLS = "day by symbol cause lasting scope source_date source_url why checked".split()


def ready(out, now):
    D = rank_days(out)[-1]; want = expected_session(now)
    if D != want: raise SystemExit(f"NOT READY: the newest ranks are for {D}, the last finished session is {want}. Run the engine first; a call logged now could already know the outcome.")
    if now.weekday() < 5 and 570 <= now.hour * 60 + now.minute < 990: raise SystemExit("NOT READY: market hours. Calls are logged between 16:30 and the next 9:30 ET.")
    return D


def ask_list(out, D):
    """Tonight's session 1 moves, topped up to 8 with the largest unexplained 5-session moves not labelled in 2 weeks."""
    ev = pd.read_csv(out / "events" / f"{D}.csv"); mi = pd.read_csv(out / "misses" / f"{D}.csv"); p = out / "cause_labels.csv"
    lab = pd.read_csv(p) if p.exists() else pd.DataFrame(columns=["day", "symbol"]); recent = set(lab[pd.to_datetime(lab.day) > pd.Timestamp(D) - timedelta(days=14)].symbol) - set(lab[lab.day == D].symbol)
    a = [(r.symbol, f"{r.move:+.1f}% vs the average stock on {D}") for r in ev[ev.session == 1].assign(a=lambda q: q.move.abs()).sort_values("a", ascending=False).head(15).itertuples()]; have = {s for s, _ in a}
    return a + [(r.symbol, f"{r.raw:+.1f}% over the 5 sessions to {D}") for r in mi.assign(a=mi.move.abs()).sort_values("a", ascending=False).itertuples() if r.symbol not in recent | have][:max(0, 8 - len(a))], set(ev.symbol)


def screen(rows, job, D, today, known, moved, asked):
    out, seen = [], set()
    for r in rows:
        r = {k: (re.sub(r"[\r\n,]+", " ", str(v)).strip() if k != "source_url" else str(v).strip()) if v is not None else "" for k, v in r.items()}; s = r["symbol"] = r.get("symbol", "").upper().replace("$", "").replace(".", "-"); d = pd.to_datetime(r.get("source_date"), errors="coerce", format="%Y-%m-%d"); w = ""
        r["direction"], r["scope"], r["cause"], r["checked"] = r.get("direction", "").lower(), r.get("scope", "").lower(), r.get("cause", "").upper(), r.get("checked", "").lower()
        if s in seen: w = "repeated"
        elif s not in known: w = "not a scored stock"
        elif r["scope"] not in ("theme", "individual"): w = "scope missing"
        elif job == "A" and s in moved: w = "already moved"
        elif job == "A" and r["direction"] not in ("up", "down"): w = "direction missing"
        elif job == "A" and (pd.isna(d) or d > today or d < pd.Timestamp(D) - timedelta(days=7)): w = "source date missing, old or in the future"
        elif job == "B" and (s not in asked or r["cause"] not in CAUSES): w = "not asked for or unknown cause"
        elif job == "B" and r["cause"] != "NONE FOUND" and (pd.isna(d) or d > today): w = "no dated source"
        if not w and r["cause"] == "NONE FOUND" and job == "B": r.update(lasting="not known", source_date="", source_url="", checked="")
        elif not w and not re.match(r"https?://\S+\.\S+$", r.get("source_url", "")): w = "no link"
        elif not w and r["checked"] not in ("yes", "unreachable"): w = "source does not back it up" if r["checked"] == "no" else "source not checked"
        seen.add(s); out.append({**r, "drop": w})
    return out


def add(path, rows, cols):
    if rows: d = pd.DataFrame(rows).reindex(columns=cols); (pd.concat([pd.read_csv(path, dtype=str), d]) if path.exists() else d).to_csv(path, index=False)


def brief(out, now):
    D = ready(out, now); ask, moved = ask_list(out, D); u = pd.read_csv(HERE / "universe.csv").set_index("symbol"); th = pd.read_csv(out / "themes" / f"{D}.csv"); p = out / "early_calls.csv"
    print(f"DAY {D}\n\nJOB B, find the cause:"); [print(f"  {s} ({u.name.get(s, '')}, {u.sub_industry.get(s, '')}): {m}") for s, m in ask]
    print("\nJOB A, skip these, they already moved:", " ".join(sorted(moved)) or "none"); q = pd.read_csv(p) if p.exists() else None
    print("Called in the last 2 weeks:", " ".join(sorted(set(q[pd.to_datetime(q.day) > pd.Timestamp(D) - timedelta(days=14)].symbol))) if q is not None else "none")
    print("Leading or arriving themes:", "; ".join(th[th.state.isin(["LEADING", "ARRIVING"])].theme)); print("Scored tickers: column 1 of", HERE / "universe.csv")


def log(out, now, by, job, file):
    D = ready(out, now); today = now.tz_localize(None).normalize(); rp = out / "research_runs.csv"; runs = pd.read_csv(rp) if rp.exists() else pd.DataFrame(columns=["day", "by", "job"])
    if ((runs.day == D) & (runs.by == by) & (runs.job == job)).any(): raise SystemExit(f"already logged for {D} by {by}, job {job}; the record is not changed")
    j = json.loads(Path(file).read_text()); rows = j["rows"] if isinstance(j, dict) else j; ask, moved = ask_list(out, D)
    R = screen(rows, job, D, today, set(pd.read_csv(HERE / "universe.csv").symbol), moved, {s for s, _ in ask}); k = [{**r, "day": D, "by": by} for r in R if not r["drop"]]; bad = [f"{r['symbol']} ({r['drop']})" for r in R if r["drop"]]
    if job == "A": add(out / "early_calls.csv", k, A_COLS); L = [f"**Early calls by {by}: {len(k)}**"] + [f"- {r['symbol']} {r['direction']} ({r['scope']}{': ' + r['theme'] if r.get('theme') else ''}): {r.get('sign', '')} [{r['source_date']}]({r['source_url']})" for r in k]
    else: add(out / "cause_labels.csv", k, B_COLS); L = [f"**Causes by {by}: {len(k)} of {len(ask)} asked**"] + [f"- {r['symbol']}: {r['cause']}, {r['scope']}, lasting {r.get('lasting', '')}. {r.get('why', '')}" for r in k]
    if bad: L.append("Left out: " + ", ".join(bad) + ".")
    pd.concat([runs, pd.DataFrame([dict(day=D, by=by, job=job, rows=len(R), kept=len(k), checked=sum(r["checked"] == "yes" for r in k), utc=time.strftime("%Y-%m-%dT%H:%M", time.gmtime()))])] if len(runs) else [pd.DataFrame([dict(day=D, by=by, job=job, rows=len(R), kept=len(k), checked=sum(r["checked"] == "yes" for r in k), utc=time.strftime("%Y-%m-%dT%H:%M", time.gmtime()))])]).to_csv(rp, index=False)
    n = out / "research" / f"{D}.md"; n.parent.mkdir(exist_ok=True); t = (n.read_text() if n.exists() else "\n## Research tonight\n") + "\n".join(L) + "\n\n"; n.write_text(t)
    for p in (out / "LATEST.md", out / "reports" / f"{D}.md"): p.write_text(p.read_text().split("\n## Research tonight\n")[0] + t)
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("do", choices=["brief", "log"]); ap.add_argument("--out", required=True); ap.add_argument("--by", default="claude", choices=["claude", "grok"]); ap.add_argument("--job", choices=["A", "B"]); ap.add_argument("--file"); a = ap.parse_args(); now = pd.Timestamp.now(tz="America/New_York")
    brief(Path(a.out), now) if a.do == "brief" else log(Path(a.out), now, a.by, a.job, a.file)
