#!/usr/bin/env python3
"""One-off download of SEC filing history for the engine's stocks (public data, manual runs only).
Writes facts.csv.gz (each reported figure with the date it was filed), filings.csv.gz (earnings releases and reports, with
acceptance time) and coverage.csv. Stays under SEC's limit of 10 requests a second."""
import argparse, re, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "ifi-lab research fairytrad888@users.noreply.github.com", "Accept-Encoding": "gzip, deflate"}
TAGS = {"RevenueFromContractWithCustomerExcludingAssessedTax": "revenue", "RevenueFromContractWithCustomerIncludingAssessedTax": "revenue", "Revenues": "revenue", "SalesRevenueNet": "revenue",
        "SalesRevenueGoodsNet": "revenue", "RevenuesNetOfInterestExpense": "revenue", "EarningsPerShareDiluted": "eps", "EarningsPerShareBasicAndDiluted": "eps", "OperatingIncomeLoss": "opinc", "NetIncomeLoss": "netinc", "GrossProfit": "gross"}
lock, nxt = threading.Lock(), [0.0]


def get(url):
    for k in range(4):
        with lock:
            w = max(0, nxt[0] - time.time()); nxt[0] = max(time.time(), nxt[0]) + .15
        time.sleep(w); r = requests.get(url, headers=UA, timeout=60)
        if r.status_code == 200: return r.json()
        if r.status_code == 404: return None
        if r.status_code == 403: raise SystemExit("SEC refused the request (403) for " + url + "; stopping, not retrying. Its reply: " + " ".join(re.sub(r"(?s)<style.*?</style>|<script.*?</script>|<[^>]+>", " ", r.text).split())[:900])
        time.sleep(10 * (k + 1))
    return None


def one(a):
    s, cik = a; F, R = [], []
    j = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json")
    for t, k in TAGS.items():
        for u, v in (((j or {}).get("facts", {}).get("us-gaap", {}).get(t) or {}).get("units", {})).items():
            if u in ("USD", "USD/shares"): F += [(s, k, t, x.get("start"), x["end"], x["val"], x["filed"], x["form"]) for x in v if x.get("start")]
    j = get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"); parts = []
    if j: parts = [j["filings"]["recent"]] + [get("https://data.sec.gov/submissions/" + f["name"]) or {} for f in j["filings"].get("files", []) if f["filingTo"] >= "2005"]
    for p in parts:
        for form, day, acc, it, per in zip(*(p.get(q, []) for q in ("form", "filingDate", "acceptanceDateTime", "items", "reportDate"))):
            if form in ("10-Q", "10-K") or (form == "8-K" and "2.02" in (it or "")): R.append((s, form, day, acc, per))
    return s, F, R


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    u = pd.read_csv(HERE / "universe.csv").symbol; m = {v["ticker"].replace(".", "-"): v["cik_str"] for v in get("https://www.sec.gov/files/company_tickers.json").values()}
    job = [(s, m[s]) for s in u if s in m]; print("matched", len(job), "of", len(u)); F, R, C = [], [], []
    with ThreadPoolExecutor(6) as p:
        for n, (s, f, r) in enumerate(p.map(one, job)):
            F += f; R += r; C.append((s, len(f), len(r)))
            if n % 200 == 0: print(n, len(F), len(R), flush=True)
    f = pd.DataFrame(F, columns="symbol item tag start end value filed form".split()).drop_duplicates(); f.sort_values(["symbol", "item", "end", "filed"]).to_csv(out / "facts.csv.gz", index=False)
    pd.DataFrame(R, columns="symbol form filed accepted period".split()).drop_duplicates().sort_values(["symbol", "accepted"]).to_csv(out / "filings.csv.gz", index=False)
    pd.DataFrame(C, columns=["symbol", "facts", "filings"]).to_csv(out / "coverage.csv", index=False); print("done", len(f), len(R), "no facts:", sum(c[1] == 0 for c in C))
