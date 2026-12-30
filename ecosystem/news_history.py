#!/usr/bin/env python3
"""One-off download of daily news volume and tone by topic from GDELT's public DOC API (manual runs only).
One request every 6 seconds, as GDELT asks. Stops if GDELT refuses."""
import argparse, json, os, time
from pathlib import Path
import pandas as pd, requests
Q = {
 "CYBR": '(cybersecurity OR ransomware OR "data breach" OR cyberattack)', "co_CRWD": 'CrowdStrike', "co_PANW": '"Palo Alto Networks"', "co_OKTA": 'Okta', "co_ZS": 'Zscaler', "co_FTNT": 'Fortinet', "co_NET": 'Cloudflare', "co_MU": '"Micron Technology"', "co_NVDA": 'Nvidia',
 "SEMI": '(semiconductor OR "AI chips" OR chipmaker)', "MEMO": '("memory chips" OR "DRAM" OR "NAND flash")', "SEQP": '("chip equipment" OR ASML OR "Applied Materials")', "OPTC": '("optical networking" OR "fiber optic" OR "optical transceiver")', "SERV": '("AI server" OR "AI servers" OR "Super Micro")', "AICL": '("AI data center" OR "AI data centers" OR "cloud computing")',
 "MEGA": '("Meta Platforms" OR Alphabet OR Amazon.com)', "SOFT": '("enterprise software" OR Salesforce OR ServiceNow)', "ITSV": '("IT services" OR Accenture OR Cognizant)', "QUAN": '"quantum computing"', "AIPW": '("data center power" OR "power demand" OR "electricity demand")', "NUCL": '(uranium OR "nuclear power" OR "nuclear reactor")', "UTIL": '("electric utility" OR "utility rates" OR "Duke Energy")', "SOLR": '("solar panels" OR "solar energy" OR "solar industry")',
 "OILG": '("oil prices" OR "crude oil")', "OSVC": '("oilfield services" OR Halliburton OR Schlumberger)', "NGAS": '("natural gas prices" OR "LNG exports")', "STEL": '("steel prices" OR steelmaker OR "steel tariffs")', "COPR": '("copper prices" OR "copper mine")', "GOLD": '("gold prices" OR "gold price")', "RARE": '("rare earth" OR "rare earths" OR lithium)', "CHEM": '("chemical industry" OR "Dow Inc" OR LyondellBasell)', "DEFN": '("Lockheed Martin" OR "Northrop Grumman" OR "defense contract")', "DRON": '("military drone" OR "military drones" OR "drone maker")', "SPCE": '("satellite launch" OR "rocket launch" OR SpaceX)',
 "BANK": '("bank earnings" OR JPMorgan OR "Bank of America")', "RBNK": '("regional bank" OR "regional banks")', "CAPM": '("Goldman Sachs" OR "private equity")', "INSU": '("insurance premiums" OR "insurance company" OR insurers)', "PAYM": '(Visa Mastercard OR PayPal OR "digital payments")', "CRYP": '(bitcoin OR cryptocurrency)', "PHAR": '("drug prices" OR "Eli Lilly" OR Pfizer)', "BIOT": '(biotech OR "clinical trial results")', "MEDT": '("medical device" OR "medical devices")', "MCAR": '("health insurer" OR "Medicare Advantage" OR UnitedHealth)',
 "HOME": '(homebuilder OR "housing starts" OR "mortgage rates")', "RETL": '("retail sales" OR Walmart)', "APPR": '(Nike OR Lululemon OR "apparel sales")', "REST": '("restaurant chain" OR McDonald\'s OR Starbucks)', "TRAV": '("travel demand" OR "cruise line" OR "hotel bookings")', "AIRL": '("airline industry" OR "Delta Air Lines" OR "United Airlines")', "AUTO": '("auto sales" OR "electric vehicles" OR automaker)', "STPL": '("Procter & Gamble" OR "Coca-Cola" OR PepsiCo)', "GAMB": '("sports betting" OR casinos)', "FRGT": '("freight rates" OR trucking)', "MACH": '(Caterpillar OR "John Deere" OR "industrial machinery")', "ENGC": '("infrastructure spending" OR "construction spending")', "REIT": '("commercial real estate" OR "office vacancy")', "TELE": '(Verizon OR T-Mobile OR "telecom industry")'}
URL = "https://api.gdeltproject.org/api/v2/doc/doc"; last = [0.]


def ask(q, mode, a, b):
    for k in range(15):
        time.sleep(max(0, last[0] + 6 - time.time())); last[0] = time.time()
        try: r = requests.get(URL, params=dict(query=q + " sourcelang:english", mode=mode, format="json", startdatetime=a + "000000", enddatetime=b + "235959"), timeout=120, headers={"User-Agent": "ifi-lab research (github.com/fairytrad888/ifi-lab)"})
        except requests.RequestException as e: print("  retry", type(e).__name__, flush=True); time.sleep(20); continue
        if r.status_code == 403: raise SystemExit("GDELT refused (403): " + r.text[:300])
        if r.status_code == 429: print("  asked to slow down", flush=True); time.sleep(60); continue
        try: t = json.loads(r.text, strict=False).get("timeline", [])
        except ValueError: print("  not JSON:", r.status_code, " ".join(r.text.split())[:200], flush=True); return None
        return [(x["date"][:8], x["value"]) for s in t[:1] for x in s["data"]]
    return None


FIRST = "CYBR co_CRWD co_PANW co_FTNT co_ZS co_OKTA SEMI MEMO RARE co_NVDA co_MU CRYP AIPW DEFN BANK OILG GOLD BIOT AUTO QUAN SOFT AIRL HOME NUCL".split()
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--minutes", type=float, default=300); ap.add_argument("--after", default=""); a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); p = out / "news.csv.gz"; t0 = time.time()
    old = pd.read_csv(p, dtype={"date": str}) if p.exists() else pd.DataFrame(columns=["topic", "measure", "date", "value"]); have = set(zip(old.topic, old.measure)); todo = FIRST + [c for c in Q if c not in FIRST]
    jobs = [(c, "vol") for c in todo]; jobs.insert(1, ("CYBR", "tone")); jobs += [(c, "tone") for c in todo[1:]]
    for c, nm in jobs:                                                       # one request covers all years; saved after every topic
        if (c, nm) in have or time.time() - t0 > a.minutes * 60: continue
        d = ask(Q[c], "timelinevol" if nm == "vol" else "timelinetone", "20170101", "20261230"); print(c, nm, None if d is None else (len(d), d[:1], d[-1:]), f"{time.time() - t0:.0f}s", flush=True)
        if not d: continue
        old = pd.concat([old, pd.DataFrame([(c, nm, x, v) for x, v in d], columns=old.columns)]) if len(old) else pd.DataFrame([(c, nm, x, v) for x, v in d], columns=old.columns); old.to_csv(p, index=False)
        if a.after: os.system(a.after)
