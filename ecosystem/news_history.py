#!/usr/bin/env python3
"""One-off download of daily news volume and tone by topic from GDELT's public DOC API (manual runs only).
One request every 6 seconds, as GDELT asks. Stops if GDELT refuses."""
import argparse, json, time
from pathlib import Path
import pandas as pd, requests
Q = {
 "CYBR": '(cybersecurity OR ransomware OR "data breach" OR cyberattack)', "co_CRWD": 'CrowdStrike', "co_PANW": '"Palo Alto Networks"', "co_OKTA": '"Okta"', "co_ZS": 'Zscaler', "co_FTNT": 'Fortinet', "co_NET": 'Cloudflare', "co_MU": '"Micron Technology"', "co_NVDA": 'Nvidia',
 "SEMI": '(semiconductor OR "AI chips" OR chipmaker)', "MEMO": '("memory chips" OR "DRAM" OR "NAND flash")', "SEQP": '("chip equipment" OR ASML OR "Applied Materials")', "OPTC": '("optical networking" OR "fiber optic" OR "optical transceiver")', "SERV": '("AI server" OR "AI servers" OR "Super Micro")', "AICL": '("AI data center" OR "AI data centers" OR "cloud computing")',
 "MEGA": '("Meta Platforms" OR Alphabet OR Amazon.com)', "SOFT": '("enterprise software" OR Salesforce OR ServiceNow)', "ITSV": '("IT services" OR Accenture OR Cognizant)', "QUAN": '"quantum computing"', "AIPW": '("data center power" OR "power demand" OR "electricity demand")', "NUCL": '(uranium OR "nuclear power" OR "nuclear reactor")', "UTIL": '("electric utility" OR "utility rates" OR "Duke Energy")', "SOLR": '("solar panels" OR "solar energy" OR "solar industry")',
 "OILG": '("oil prices" OR "crude oil")', "OSVC": '("oilfield services" OR Halliburton OR Schlumberger)', "NGAS": '("natural gas prices" OR "LNG exports")', "STEL": '("steel prices" OR steelmaker OR "steel tariffs")', "COPR": '("copper prices" OR "copper mine")', "GOLD": '("gold prices" OR "gold price")', "RARE": '("rare earth" OR "rare earths" OR lithium)', "CHEM": '("chemical industry" OR "Dow Inc" OR LyondellBasell)', "DEFN": '("Lockheed Martin" OR "Northrop Grumman" OR "defense contract")', "DRON": '("military drone" OR "military drones" OR "drone maker")', "SPCE": '("satellite launch" OR "rocket launch" OR SpaceX)',
 "BANK": '("bank earnings" OR JPMorgan OR "Bank of America")', "RBNK": '("regional bank" OR "regional banks")', "CAPM": '("Goldman Sachs" OR "private equity")', "INSU": '("insurance premiums" OR "insurance company" OR insurers)', "PAYM": '(Visa Mastercard OR PayPal OR "digital payments")', "CRYP": '(bitcoin OR cryptocurrency)', "PHAR": '("drug prices" OR "Eli Lilly" OR Pfizer)', "BIOT": '(biotech OR "clinical trial results")', "MEDT": '("medical device" OR "medical devices")', "MCAR": '("health insurer" OR "Medicare Advantage" OR UnitedHealth)',
 "HOME": '(homebuilder OR "housing starts" OR "mortgage rates")', "RETL": '("retail sales" OR Walmart)', "APPR": '(Nike OR Lululemon OR "apparel sales")', "REST": '("restaurant chain" OR McDonald\'s OR Starbucks)', "TRAV": '("travel demand" OR "cruise line" OR "hotel bookings")', "AIRL": '("airline industry" OR "Delta Air Lines" OR "United Airlines")', "AUTO": '("auto sales" OR "electric vehicles" OR automaker)', "STPL": '("Procter & Gamble" OR "Coca-Cola" OR PepsiCo)', "GAMB": '("sports betting" OR casinos)', "FRGT": '("freight rates" OR trucking)', "MACH": '(Caterpillar OR "John Deere" OR "industrial machinery")', "ENGC": '("infrastructure spending" OR "construction spending")', "REIT": '("commercial real estate" OR "office vacancy")', "TELE": '(Verizon OR T-Mobile OR "telecom industry")'}
URL = "https://api.gdeltproject.org/api/v2/doc/doc"; last = [0.]


def ask(q, mode, a, b):
    for k in range(6):
        time.sleep(max(0, last[0] + 6 - time.time())); last[0] = time.time()
        try: r = requests.get(URL, params=dict(query=q + " sourcelang:english", mode=mode, format="json", startdatetime=a + "000000", enddatetime=b + "235959"), timeout=120, headers={"User-Agent": "ifi-lab research (github.com/fairytrad888/ifi-lab)"})
        except requests.RequestException as e: print("  retry", type(e).__name__, flush=True); time.sleep(20); continue
        if r.status_code == 403: raise SystemExit("GDELT refused (403): " + r.text[:300])
        if r.status_code == 429: print("  asked to slow down", flush=True); time.sleep(30 * (k + 1)); continue
        try: t = json.loads(r.text, strict=False).get("timeline", [])
        except ValueError: print("  not JSON:", r.status_code, " ".join(r.text.split())[:200], flush=True); return None
        return [(x["date"][:8], x["value"]) for s in t[:1] for x in s["data"]]
    return None


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--years", default="2017-2019,2020-2022,2023-2026"); a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); rows, t0 = [], time.time()
    for n, (c, q) in enumerate(Q.items()):
        for m, nm in (("timelinevol", "vol"), ("timelinetone", "tone")):
            for y in a.years.split(","):
                y0, y1 = y.split("-"); d = ask(q, m, f"{y0}0101", f"{y1}1231" if y1 != "2026" else "20261230")
                if n == 0: print(c, nm, y, None if d is None else (len(d), d[:2], d[-1:]), flush=True)
                rows += [(c, nm, d_, v) for d_, v in d or []]
        got = sum(r[0] == c for r in rows); print(f"{n + 1}/{len(Q)} {c}: {got} values, {time.time() - t0:.0f}s", flush=True)
        if n == 1 and not rows: raise SystemExit("no data for the first two topics; stopped")
        pd.DataFrame(rows, columns=["topic", "measure", "date", "value"]).to_csv(out / "news.csv.gz", index=False)
