#!/usr/bin/env python3
"""One-off download of public SEC filing history for the engine's stocks. Needs only python3 and curl, no installs.
Run on a normal home connection:  python3 sec_history.py [--out DIR]
Writes facts.csv.gz (each reported figure with the date it was filed), filings.csv.gz (earnings releases and reports) and
coverage.csv, then a single zip. Sends at most about 6 requests a second (SEC allows 10) and stops if SEC refuses."""
import argparse, csv, gzip, io, json, os, re, subprocess, sys, time, zipfile
from pathlib import Path
UNIVERSE = "https://raw.githubusercontent.com/fairytrad888/ifi-lab/main/ecosystem/universe.csv"
TAGS = {"RevenueFromContractWithCustomerExcludingAssessedTax": "revenue", "RevenueFromContractWithCustomerIncludingAssessedTax": "revenue", "Revenues": "revenue", "SalesRevenueNet": "revenue",
        "SalesRevenueGoodsNet": "revenue", "RevenuesNetOfInterestExpense": "revenue", "EarningsPerShareDiluted": "eps", "EarningsPerShareBasicAndDiluted": "eps", "OperatingIncomeLoss": "opinc", "NetIncomeLoss": "netinc", "GrossProfit": "gross"}
last = [0.0]
ua = [""]


def contact():
    """SEC asks automated tools to declare a name and a contact email. It goes to SEC only and is not saved in any file."""
    e = os.environ.get("SEC_CONTACT", "").strip()
    if not e and sys.stdin.isatty(): e = input("Contact email to declare to SEC (sent to SEC only, not saved): ").strip()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", e) or "noreply" in e: sys.exit("A real contact email is needed. Nothing was sent to SEC.")
    ua[0] = "ifi-lab " + e


def fetch(url):
    for k in range(4):
        time.sleep(max(0, last[0] + .16 - time.time())); last[0] = time.time()
        r = subprocess.run(["curl", "-sS", "--compressed", "-m", "90", "-A", ua[0], "-w", "\n%{http_code}", url], capture_output=True)
        body, _, code = r.stdout.rpartition(b"\n"); code = code.decode() or "000"
        if code == "200": return body
        if code == "404": return None
        if code == "403": sys.exit(f"Refused (403) for {url}. Stopped, nothing more was sent. SEC's reply: " + " ".join(re.sub(r"(?s)<style.*?</style>|<script.*?</script>|<[^>]+>", " ", body.decode("utf-8", "replace")).split())[:700])
        time.sleep(5 * (k + 1))
    return None


def get(url):
    b = fetch(url); return json.loads(b) if b else None


def one(s, cik):
    F, R = set(), set(); j = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json") or {}
    for t, k in TAGS.items():
        for u, v in (((j.get("facts") or {}).get("us-gaap") or {}).get(t) or {}).get("units", {}).items():
            if u in ("USD", "USD/shares"): F |= {(s, k, t, x["start"], x["end"], x["val"], x["filed"], x["form"]) for x in v if x.get("start")}
    j = get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
    parts = [j["filings"]["recent"]] + [get("https://data.sec.gov/submissions/" + f["name"]) or {} for f in j["filings"].get("files", []) if f["filingTo"] >= "2005"] if j else []
    for p in parts:
        for form, day, acc, it, per in zip(*(p.get(q, []) for q in ("form", "filingDate", "acceptanceDateTime", "items", "reportDate"))):
            if form in ("10-Q", "10-K") or (form == "8-K" and "2.02" in (it or "")): R.add((s, form, day, acc, per))
    return sorted(F), sorted(R)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="sec_history"); a = ap.parse_args(); contact(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent / "universe.csv"; txt = here.read_text() if here.exists() else fetch(UNIVERSE).decode()
    u = [r["symbol"] for r in csv.DictReader(io.StringIO(txt))]; m = {v["ticker"].replace(".", "-"): v["cik_str"] for v in get("https://www.sec.gov/files/company_tickers.json").values()}
    job = [(s, m[s]) for s in u if s in m]; print(f"{len(job)} of {len(u)} stocks matched. About 10 to 20 minutes.", flush=True); C = []; t = time.time()
    with gzip.open(out / "facts.csv.gz", "wt", newline="") as f1, gzip.open(out / "filings.csv.gz", "wt", newline="") as f2:
        w1, w2 = csv.writer(f1), csv.writer(f2); w1.writerow("symbol item tag start end value filed form".split()); w2.writerow("symbol form filed accepted period".split())
        for n, (s, c) in enumerate(job, 1):
            F, R = one(s, c); w1.writerows(F); w2.writerows(R); C.append((s, len(F), len(R)))
            if n % 100 == 0: print(f"{n}/{len(job)}  {time.time() - t:.0f}s", flush=True)
    with open(out / "coverage.csv", "w", newline="") as f: csv.writer(f).writerows([("symbol", "facts", "filings"), *C])
    with zipfile.ZipFile(f"{out}.zip", "w") as z: [z.write(out / k, k) for k in ("facts.csv.gz", "filings.csv.gz", "coverage.csv")]
    print("Done:", sum(c[1] for c in C), "figures,", sum(c[2] for c in C), "filings. File:", Path(f"{out}.zip").resolve())


if __name__ == "__main__": main()
