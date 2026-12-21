"""Owner's daily watches (daily bars, after each close).

Ladder for a support/resistance watch, on daily bars since `since`:
  below support      latest close < support (reclaim needed)
  reclaimed          latest close >= support, resistance not tested yet
  resistance tested  a daily high >= resistance; waiting for the pullback
  pullback held      after the test, a down day (close < prior close) whose low stayed >= support - 0.5% and closed
                     >= support, with no close below support since the test  -> the setup the owner asked for
  failed             a close below support after the resistance test
Pullback watch (mode: pullback; support S, zone z%), on daily bars since `since`:
  above zone         no low has come within z% of S yet (waiting for the pullback)
  in zone, holding   a low reached S*(1+z%) or lower and every close stayed >= S
  supported, turned up  after the first zone touch, a green day closing above the prior day's high, closes still >= S
  support broken     a daily close below S
Level watch (mode: level): `close_above` X -> today's daily close above X = "above", else "below" (and whether the high
reached it). Can be combined with `week_close_above`. `manual` notes are echoed (checks the owner does by hand).
Daily RSI(14) (Wilder) is reported with every watch; with `rsi_level`, also above/below that level and any cross today.
With `week_close_above` (+ `week_ending`): the week's close so far vs that level (final on the week's last trading day).
Green-volume check: green days since `since` with volume vs the 20-day average; "expanding" when the latest two green
days rise in volume and the latest is >= 1.0x average.

  python -m revlearn.daily_watch     (writes daily/<date>.md and appends daily_log.csv in the results folder)
"""
from __future__ import annotations

import csv
from pathlib import Path

import pandas as pd
import yaml

from weekscan import marketdata as md

from .run import out_dir

FILE = Path(__file__).resolve().parent / "daily_watch.yaml"


def rsi(c: pd.Series, n: int = 14) -> pd.Series:
    dlt = c.diff()
    up = dlt.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-dlt.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def grade_pullback(d: pd.DataFrame, s: pd.DataFrame, e: dict) -> tuple[str, str]:
    sup = float(e["support"])
    zone = sup * (1 + float(e.get("zone_pct", 1.5)) / 100)
    broke = s[s["close"] < sup]
    if len(broke):
        return "support broken", f"closed {broke['close'].iloc[0]:.2f} < {sup:g} on {broke.index[0].date()}"
    touch = s[s["low"] <= zone]
    if not len(touch):
        return "above zone", (f"lowest low {s['low'].min():.2f}; zone {sup:g}–{zone:.2f} "
                              f"({(s['close'].iloc[-1] / sup - 1):.1%} above support)")
    t = touch.index[0]
    after = s[s.index > t]
    prev_hi = d["high"].shift(1).reindex(after.index)
    turn = after[(after["close"] > after["open"]) & (after["close"] > prev_hi)]
    if len(turn):
        return "supported, turned up", (f"zone touched {t.date()} (low {s.loc[t, 'low']:.2f}); turned up "
                                        f"{turn.index[0].date()} closing {turn['close'].iloc[0]:.2f}")
    return "in zone, holding", f"zone touched {t.date()} (low {s.loc[t, 'low']:.2f}); closes holding ≥ {sup:g}"


def grade(d: pd.DataFrame, e: dict) -> dict:
    avg = d["volume"].shift(1).rolling(20, min_periods=10).mean()
    s = d[d.index >= pd.Timestamp(e["since"])]
    sup, res = float(e.get("support", "nan")), float(e.get("resistance", "nan"))
    out = {"symbol": e["symbol"], "date": str(d.index[-1].date()), "close": float(d["close"].iloc[-1])}
    if s.empty:
        return {**out, "status": "no bars since start", "detail": ""}
    c, lo, hi = s["close"], s["low"], s["high"]
    tests = s.index[hi >= res] if e.get("mode", "sr") == "sr" else []
    if e.get("mode") == "level":
        if e.get("close_above") is not None:
            lv = float(e["close_above"])
            cl, hi_ = float(d["close"].iloc[-1]), float(d["high"].iloc[-1])
            status = f"close above {lv:g}" if cl > lv else f"close below {lv:g}"
            det = (f"close {cl:.2f} vs {lv:g} ({cl / lv - 1:+.1%}); high {hi_:.2f}"
                   + (" reached it intraday" if hi_ >= lv and cl <= lv else ""))
        else:
            status, det = "weekly level watch", f"close {d['close'].iloc[-1]:.2f}"
    elif e.get("mode") == "pullback":
        status, det = grade_pullback(d, s, e)
    elif len(tests):
        t = tests[0]
        after = s[s.index > t]
        broke = after[after["close"] < sup]
        prev = s["close"].shift(1)
        pulls = after[(after["close"] < prev.reindex(after.index)) & (after["low"] >= sup * 0.995) & (after["close"] >= sup)]
        if len(broke):
            status, det = "failed", f"tested {res:g} on {t.date()}, then closed {broke['close'].iloc[0]:.2f} < {sup:g} on {broke.index[0].date()}"
        elif len(pulls):
            p = pulls.index[0]
            status, det = "pullback held", f"tested {res:g} on {t.date()} (high {hi[t]:.2f}); pullback {p.date()} low {lo[p]:.2f} held {sup:g}, close {c[p]:.2f}"
        else:
            status, det = "resistance tested", f"high {hi[t]:.2f} on {t.date()}; waiting for a pullback that holds {sup:g}"
    elif c.iloc[-1] >= sup:
        status, det = "reclaimed", f"close {c.iloc[-1]:.2f} ≥ {sup:g}; best high {hi.max():.2f}, needs {res:g}"
    else:
        status, det = "below support", f"close {c.iloc[-1]:.2f} < {sup:g}; best high {hi.max():.2f}"
    r_ser = rsi(d["close"])
    if e.get("rsi_level") is not None:
        lv, now_, prev = float(e["rsi_level"]), float(r_ser.iloc[-1]), float(r_ser.iloc[-2])
        cross = " (crossed up today)" if prev < lv <= now_ else " (crossed down today)" if prev >= lv > now_ else ""
        out["rsi_vs_level"] = f"{now_:.1f} {'above' if now_ >= lv else 'below'} {lv:g}{cross}"
    if e.get("week_close_above") is not None:
        lv = float(e["week_close_above"])
        last = d.index[-1]
        wk_start = last - pd.Timedelta(days=last.weekday())
        wk = d[d.index >= wk_start]
        end = pd.Timestamp(e.get("week_ending", str((wk_start + pd.Timedelta(days=4)).date())))
        final = last >= end
        out["week_close"] = (f"week of {wk_start.date()}: {'final' if final else 'so far'} close {wk['close'].iloc[-1]:.2f} "
                             f"{'>' if wk['close'].iloc[-1] > lv else '≤'} {lv:g} "
                             f"({'PASS' if wk['close'].iloc[-1] > lv else 'FAIL'}{'' if final else ', provisional'}); "
                             f"week open {wk['open'].iloc[0]:.2f}")
    if e.get("ifi_weekly"):
        from datetime import datetime, timedelta, timezone
        from weekscan.marketdata import weekly
        from .watchlist import ifi_flags
        last = d.index[-1]
        fri = last + timedelta(days=(4 - last.weekday()) % 7)
        incl = datetime.combine((fri + timedelta(days=1)).date(), datetime.min.time(), tzinfo=timezone.utc)
        f = ifi_flags(weekly(d, incl))
        out["ifi_weekly"] = f"week ending {fri.date()}{'' if last.weekday() >= 3 and last >= fri - timedelta(days=1) else ' (forming)'}: {f['ifi']}"
    g = s[s["close"] > s["open"]]
    vr = (g["volume"] / avg.reindex(g.index)).round(2)
    expanding = len(g) >= 2 and g["volume"].iloc[-1] > g["volume"].iloc[-2] and vr.iloc[-1] >= 1.0
    if e.get("manual"):
        out["manual"] = e["manual"]
    out.update(status=status, detail=det, green_days=len(g),
               green_vol=", ".join(f"{t.date():%m-%d} {v:.2f}×" for t, v in vr.items()),
               expanding_green_vol=bool(expanding), rsi=round(float(rsi(d["close"]).iloc[-1]), 1),
               today=("green" if d["close"].iloc[-1] > d["open"].iloc[-1] else "red")
               + f" {d['open'].iloc[-1]:.2f}→{d['close'].iloc[-1]:.2f}, H {d['high'].iloc[-1]:.2f} L {d['low'].iloc[-1]:.2f}, "
               + f"vol {d['volume'].iloc[-1] / avg.iloc[-1]:.2f}× avg")
    return out


def main() -> int:
    watches = yaml.safe_load(FILE.read_text()) or []
    import time
    daily, missing = md.daily([e["symbol"] for e in watches], "3y")
    for attempt in range(3):                      # yfinance's cache can lock under threads; retry one by one
        if not missing:
            break
        time.sleep(5)
        for t in list(missing):
            got, _ = md.daily([t], "3y")
            daily.update(got)
        missing = [t for t in missing if t not in daily]
    rows = [grade(daily[e["symbol"]], e) if e["symbol"] in daily else {"symbol": e["symbol"], "status": "no data"}
            for e in watches]
    out = out_dir(None)
    day = max((r.get("date", "") for r in rows), default="none")
    (out / "daily").mkdir(parents=True, exist_ok=True)
    L = [f"# Daily watch · {day}", "",
         "| stock | close | status | detail | today | RSI(14) | green-day volume (vs 20-day avg) | expanding |",
         "|---|---|---|---|---|---|---|---|"]
    extra = [f"- **{r['symbol']}**: " + "; ".join(x for x in (r.get("rsi_vs_level") and f"RSI {r['rsi_vs_level']}",
                                                             r.get("week_close"),
                                                             r.get("ifi_weekly") and f"IFI {r['ifi_weekly']}",
                                                             r.get("manual") and f"manual check: {r['manual']}") if x)
             for r in rows if r.get("rsi_vs_level") or r.get("week_close") or r.get("ifi_weekly") or r.get("manual")]
    for r in rows:
        L.append(f"| {r['symbol']} | {r.get('close', float('nan')):.2f} | **{r['status']}** | {r.get('detail', '')} | "
                 f"{r.get('today', '')} | {r.get('rsi', '')} | {r.get('green_vol', '')} | {'yes' if r.get('expanding_green_vol') else 'no'} |")
    if extra:
        L += [""] + extra
    (out / "daily" / f"{day}.md").write_text("\n".join(L) + "\n")
    f = out / "daily_log.csv"
    new = not f.exists()
    with f.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["date", "symbol", "close", "status", "detail", "today", "green_vol",
                                           "expanding_green_vol", "green_days", "rsi", "rsi_vs_level", "week_close", "ifi_weekly"],
                           extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerows(rows)
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
