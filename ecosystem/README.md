# Ecosystem engine

Market -> sector -> theme -> leader or laggard -> cause, scored every session. Paper research only.

**Why it learns fast.** It does not wait for a few dozen paper trades. Each session it ranks about 1,150 stocks on 12
frozen signals, stores the ranks, and measures how well the ranks lined up with the next 5 sessions, after removing market
sensitivity, size, volatility, momentum, theme strength and sector.

**Verdicts.** One sequential test per signal on the 5-session links. It asks "is the link 3% or more, or nothing?" and stops
at the first crossing: CONFIRMED (about a 1% chance if the signal is empty) or TOO WEAK (which includes real links near 1%).
At least 15 scored sessions are needed.

**Rules.**
- Ranks are written once, after the close and before the next open. They are never revised.
- Signal definitions in `engine.py` are frozen. A changed signal gets a new name and starts from zero.
- Live record starts with the ranks of 2026-12-24, entered at the 2026-12-28 open.
- New signals come from the "unexplained moves" table and must be registered before they are scored.

**Files on the `eco-results` branch:** `LATEST.md` (read this), `reports/`, `ranks/`, `themes/`, `snapshots/` (Yahoo growth,
estimates, short interest as seen that day), `scores.csv`, `verdicts.csv`, `picks.csv`, `misses/`, and optional
`cause_labels.csv` and `early_calls.csv`.
`events/` holds the two-session read: THEME, INDIVIDUAL or UNCLEAR. Early calls are judged at 10 sessions.

Run by hand: `python -m ecosystem.engine --out DIR` (not between 9:30 and 16:30 ET on weekdays).

**Nightly research, free.** The evening Claude task looks for early signs (Job A) and causes of today's moves (Job B) with
web search, opens each source, and files the rows through `research.py`, which leaves out anything unscored, already moved,
undated, old, without a link, or not backed by its source. Grok's free scheduled automation can add calls the same way
(`--by grok`); each source is scored separately. No paid API and no key are used. Files: `early_calls.csv`,
`cause_labels.csv`, `research_runs.csv`, `research/`.
