#!/usr/bin/env python3
"""Files Grok's answers after plain checks. Grok does the research, in its own free scheduled automations (no scraping, no
key, no paid service); Claude only collects the email, opens the sources and runs this.
  python -m ecosystem.research ask --out DIR                         writes ask.md, the public list Grok explains
  python -m ecosystem.research log --out DIR --file email.txt [--checks checks.json]
Grok's email shows only about 1,000 characters, so each job has its own short email, one line per row, copied unchanged:
  A | symbol | T or I (theme or individual) | theme | up or down | fact | MM-DD | source name   -> early_calls.csv
  S | symbol | bull, bear or split | early or crowded | reason                                 -> sentiment.csv
  B | symbol | cause | yes or no (lasting) | T or I | why | MM-DD | source name                 -> cause_labels.csv
checks.json: {"A:MP": {"ok": "yes", "url": "https://..."}}; yes = Claude found the source and it says so, no = it does not,
unreachable = not found or not open to Claude (usual for X posts).
Rows are added once and never edited."""
import argparse, json, re, time
from datetime import timedelta
from pathlib import Path
import pandas as pd
from ecosystem.engine import HERE, expected_session, rank_days
CAUSES = ["EARNINGS", "DEAL", "ANALYST", "POLICY", "THEME", "OWNERSHIP", "NONE FOUND"]
A_COLS = "day by symbol scope direction sign source_date source source_url theme checked".split()
S_COLS = "day by symbol mood stage direction moved reason".split()
FIELDS = {"A": "symbol scope theme direction sign source_date source", "S": "symbol mood stage reason", "B": "symbol cause lasting scope why source_date source"}
WORDS = {"t": "theme", "i": "individual", "bull": "bullish", "bear": "bearish"}
B_COLS = "day by symbol cause lasting scope source_date source source_url why checked".split()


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


def parse(text, today):
    """Rows by job from the email text. A line with the wrong number of fields, or cut off, is reported and not repaired."""
    out, bad = {"A": [], "S": [], "B": []}, []
    sy = r"\s?\|\s?[A-Za-z.\-]{1,6}\s?\|\s?"                                   # Gmail's plain text can join the lines, so split at each row start
    text = re.sub(rf"(?:^|\s)(?=(?:A{sy}(?:T|I|theme|individual)\s?\||S{sy}(?:bull|bear|split)|B{sy}(?:{'|'.join(CAUSES)})))", "\n", text)
    for ln in text.splitlines():
        c = [x.strip(" *`") for x in ln.strip(" >*-`\t").strip("|").split("|")]; k = c[0].upper()
        if k not in FIELDS or len(c) < 2: continue
        f = FIELDS[k].split()
        if k == "B" and len(c) > 2 and c[2].upper() == "NONE FOUND": c = [*c[:3], "", "I", "", "", ""]
        if len(c) - 1 != len(f) or ln.rstrip().endswith(("...", "\u2026")): bad.append(ln.strip()[:80]); continue
        r = dict(zip(f, c[1:])); r.update({q: WORDS.get(r[q].lower(), r[q].lower()) for q in ("scope", "mood", "stage", "direction", "lasting") if q in r})
        m = re.fullmatch(r"(?:(\d{4})-)?(\d{1,2})[-/](\d{1,2})", r.get("source_date", ""))
        if m:                                                                # MM-DD: the latest such day that is not in the future
            y = int(m[1] or today.year); d = pd.to_datetime(f"{y}-{int(m[2]):02d}-{int(m[3]):02d}", errors="coerce")
            if not m[1] and pd.notna(d) and d > today + timedelta(days=2): d = d - pd.DateOffset(years=1)
            r["source_date"] = str(d.date()) if pd.notna(d) else ""
        out[k].append(r)
    return out, bad


def screen(rows, job, D, today, known, moved, asked):
    out, seen = [], set()
    for r in rows:
        r = {k: (re.sub(r"[\r\n,]+", " ", str(v)).strip() if k != "source_url" else str(v).strip()) if v is not None else "" for k, v in r.items()}; s = r["symbol"] = r.get("symbol", "").upper().replace("$", "").replace(".", "-"); d = pd.to_datetime(r.get("source_date"), errors="coerce", format="%Y-%m-%d"); w = ""
        r["direction"], r["scope"], r["cause"], r["checked"] = r.get("direction", "").lower(), r.get("scope", "").lower(), r.get("cause", "").upper(), r.get("checked", "").lower()
        if s in seen: w = "repeated"
        elif s not in known: w = "not a scored stock"
        elif job != "S" and r["scope"] not in ("theme", "individual"): w = "scope missing"
        elif job == "S" and (r.get("mood", "").lower() not in ("bullish", "bearish", "split") or r.get("stage", "").lower() not in ("early", "crowded")): w = "mood or stage missing"
        elif job == "A" and s in moved: w = "already moved"
        elif job == "A" and r["direction"] not in ("up", "down"): w = "direction missing"
        elif job == "A" and (pd.isna(d) or d > today or d < pd.Timestamp(D) - timedelta(days=7)): w = "source date missing, old or in the future"
        elif job == "B" and (s not in asked or r["cause"] not in CAUSES): w = "not asked for or unknown cause"
        elif job == "B" and r["cause"] != "NONE FOUND" and (pd.isna(d) or d > today): w = "no dated source"
        if not w and r["cause"] == "NONE FOUND" and job == "B": r.update(lasting="not known", source_date="", source_url="", checked="")
        elif not w and job == "A" and len(r.get("sign", "")) < 8: w = "no fact given"
        elif not w and job != "S" and r["checked"] not in ("yes", "unreachable"): w = "source does not back it up" if r["checked"] == "no" else "source not checked"
        if job == "S": r.update(mood=r.get("mood", "").lower(), stage=r.get("stage", "").lower(), moved=s in moved, direction={"bullish": "up", "bearish": "down"}.get(r.get("mood", "").lower(), ""))
        seen.add(s); out.append({**r, "drop": w})
    return out


def add(path, rows, cols):
    if rows: d = pd.DataFrame(rows).reindex(columns=cols); (pd.concat([pd.read_csv(path, dtype=str), d]) if path.exists() else d).to_csv(path, index=False)


def ask(out, now):
    D = ready(out, now); q, _ = ask_list(out, D); u = pd.read_csv(HERE / "universe.csv").set_index("symbol")
    t = f"Date: {D}\n\nStocks to explain:\n" + "\n".join(f"{s} ({u.name.get(s, '')}): {m}" for s, m in q) + "\n"; (out / "ask.md").write_text(t); print(t)


def log(out, now, by, file, checks, test=False):
    D = rank_days(out)[-1] if test else ready(out, now); today = now.tz_localize(None).normalize(); rp = out / "research_runs.csv"; runs = pd.read_csv(rp) if rp.exists() else pd.DataFrame(columns=["day", "by", "job"])
    text = Path(file).read_text(); got, odd = parse(text, today); ck = {k.upper(): v if isinstance(v, dict) else {"ok": v} for k, v in json.loads(Path(checks).read_text()).items()} if checks else {}; q, moved = ask_list(out, D); known = set(pd.read_csv(HERE / "universe.csv").symbol); L, new = [], []
    raw = out / "research"; raw.mkdir(exist_ok=True)
    if not test: (raw / f"{D}_{by}.txt").open("a").write(text.rstrip() + "\n")
    for job, file_, cols, name in (("A", "early_calls.csv", A_COLS, "Early calls"), ("S", "sentiment.csv", S_COLS, "Crowd mood"), ("B", "cause_labels.csv", B_COLS, "Causes")):
        if not got[job]: continue
        if ((runs.day == D) & (runs.by == by) & (runs.job == job)).any() and not test: print(f"job {job} is already logged for {D}; not changed"); continue
        rows = [{**r, "checked": ck.get(f"{job}:{r['symbol'].upper()}", {}).get("ok", ""), "source_url": ck.get(f"{job}:{r['symbol'].upper()}", {}).get("url", "")} for r in got[job]]; Z = screen(rows, job, D, today, known, moved, {s for s, _ in q}); k = [{**r, "day": D, "by": by} for r in Z if not r["drop"]]
        if not test: add(out / file_, k, cols)
        L.append(f"**{name} by {by}: {len(k)} kept of {len(Z)}**")
        for r in k:
            src = (f" [{r['source']} {r['source_date']}]({r['source_url']})" if r["source_url"] else f" ({r['source']} {r['source_date']}, not verified)") if r.get("source") else ""
            L.append(f"- {r['symbol']} " + (f"{r['direction']} ({r['scope']}{': ' + r['theme'] if r['theme'] else ''}): {r['sign']}" if job == "A" else f"{r['mood']}, {r['stage']}: {r['reason']}" if job == "S" else f"{r['cause']}, {r['scope']}, lasting {r['lasting']}. {r['why']}") + src)
        bad = [f"{r['symbol']} ({r['drop']})" for r in Z if r["drop"]]
        if bad: L.append("Left out: " + ", ".join(bad) + ".")
        L.append(""); new.append(dict(day=D, by=by, job=job, rows=len(Z), kept=len(k), checked=sum(r["checked"] == "yes" for r in k), utc=time.strftime("%Y-%m-%dT%H:%M", time.gmtime())))
    if odd: L.append(f"{len(odd)} lines were cut off or had the wrong number of fields, and were left out.")
    if test: print("TEST: nothing was written\n\n" + "\n".join(L)); return
    if not new: print("nothing new to file"); return
    pd.concat([runs, pd.DataFrame(new)] if len(runs) else [pd.DataFrame(new)]).to_csv(rp, index=False); n = raw / f"{D}.md"; t = (n.read_text() if n.exists() else "\n## Grok\n") + "\n".join(L) + "\n"; n.write_text(t)
    for p in (out / "LATEST.md", out / "reports" / f"{D}.md"): p.write_text(p.read_text().split("\n## Grok\n")[0] + t)
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("do", choices=["ask", "log"]); ap.add_argument("--out", required=True); ap.add_argument("--by", default="grok"); ap.add_argument("--file"); ap.add_argument("--checks"); ap.add_argument("--test", action="store_true", help="check an answer at any hour and write nothing"); a = ap.parse_args(); now = pd.Timestamp.now(tz="America/New_York")
    ask(Path(a.out), now) if a.do == "ask" else log(Path(a.out), now, a.by, a.file, a.checks, a.test)
