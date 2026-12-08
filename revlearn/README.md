# IFI reversal learner (`revlearn/`)

Every Saturday (16:40 UTC, after the weekly scan) it:

1. **Flags** every S&P 1500 stock whose weekly chart prints an accumulation event this week: the live weekscan v1.1
   arm (a red A&D accumulation bar paired with another bullish signal within 4 weeks), without the group gate.
2. **Rebuilds the history** of those events since ~2008 with about 60 point-in-time features:
   - *chart character*: the Review 2b rules C1–C7 (decisive candle, rejection wick, earlier accumulation that held,
     new 2-year low, unrepaired gap-down, group ratio at its Trend line from below, down count 7–9), candle shape, stop
     width, depth, 40-week trend, prior returns, volume surge, RSI, stage, pairing mix, group state and breadth, leader;
   - *macro landscape*: SPY drawdown and trend, VIX level / percentile / term structure, 10-year yield change, 10y–3m
     curve, credit (HYG/IEF), dollar, copper/gold, equal-weight and small caps vs SPY, and how many stocks are printing
     red accumulation bars or sit above their 40-week average.
3. **Labels** each past event: *reversal up* = a weekly high reaches entry + 2R before a weekly close below the
   accumulation low, within 13 weeks (risk floored at 1 weekly ATR; a week that does both counts as the stop).
4. **Learns walk-forward** (logistic and shallow boosted trees). Each year is predicted only by a model trained on
   outcomes already resolved before it. The probability is shown as **trusted** only if, over the last 6 walk-forward
   years, it beats the running base rate (Brier skill > 0) and the AUC's week-cluster 90% CI is above 0.5.
5. **Scores this week's flags** with a calibrated probability and the features pushing it up and down.
6. **Keeps a knowledge registry.** Single conditions that look stable in discovery are frozen (definition, cut point,
   direction, date) and from then on judged only on later events: *tracking → confirmed / not confirmed / reversed*.
7. **Logs every prediction before its outcome exists** (`predictions_log.csv`) and scores the log as outcomes resolve.
   That live record is the test that counts.

## Honesty guards
- R007 sets **S3 and E** (the T2 holdout) never enter training, the knowledge table or the backtest numbers; their
  live flags are still reported. The list is read from `r007-results/universe_sets.csv`.
- Features use bars up to the event week only (tested by deleting later bars at random cut weeks).
- Events match `weekscan.scan.step` arms week by week (tested).
- History uses today's index members (survivorship) and data earlier IFI tests already used, so walk-forward numbers
  are hypothesis-grade. With ~150 conditions some will look stable by luck; only the forward record confirms.

## Files on `revlearn-results`
`LATEST.md` (this week), `weeks/<friday>/CANDIDATES.md` + `candidates.csv`, `events.csv.gz` (all events, features,
outcomes), `walkforward.json`, `knowledge.csv`, `coefficients.csv`, `registry.json`, `predictions_log.csv`,
`ledger_weeks.txt`, `live_scorecard.json`, `RUN.json`, `universe.csv`.

## Run
`python revlearn/tests/test_revlearn.py` (synthetic, offline) · `R007_SETS=<universe_sets.csv> python -m revlearn.run --no-push`
