"""Daily bars for a few symbols (owner's close checks). python -m revlearn.quotes NFLX CENTA ...
Writes quotes/<last date>.md to the results folder: last 5 daily bars, 20-day average volume, close location."""
from __future__ import annotations

import sys
from pathlib import Path

from weekscan import marketdata as md

from .run import out_dir


def main(argv=None) -> int:
    syms = [s.upper() for s in (argv if argv is not None else sys.argv[1:])]
    daily, missing = md.daily(syms, "3mo")
    L, last = [], None
    for s in syms:
        d = daily.get(s)
        if d is None or d.empty:
            L.append(f"## {s}\nno data\n")
            continue
        avg = d["volume"].iloc[-21:-1].mean()
        last = max(last or d.index[-1], d.index[-1])
        L += [f"## {s} (20-day avg volume {avg / 1e6:.2f}M)", "", "| date | open | high | low | close | volume | vs avg | color | close loc |",
              "|---|---|---|---|---|---|---|---|---|"]
        for t, r in d.tail(5).iterrows():
            rng = r["high"] - r["low"]
            L.append(f"| {t.date()} | {r['open']:.2f} | {r['high']:.2f} | {r['low']:.2f} | {r['close']:.2f} | "
                     f"{r['volume'] / 1e6:.2f}M | {r['volume'] / avg:.2f}× | {'green' if r['close'] > r['open'] else 'red'} | "
                     f"{(r['close'] - r['low']) / rng if rng else 0:.2f} |")
        L.append("")
    out = out_dir(None) / "quotes"
    out.mkdir(parents=True, exist_ok=True)
    f = out / f"{last.date() if last is not None else 'none'}.md"
    f.write_text(f"# Daily bars (Yahoo), missing: {missing}\n\n" + "\n".join(L))
    print(f.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
