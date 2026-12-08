# IFI reversal learner · week ending 2026-12-04

_Run 2026-12-08 23:25 UTC · model d62a0740a52d · 1477 stocks read · 4515 resolved past events to learn from · missing data: 11_

- embargo: 272 symbols of R007 sets S3+E kept out of learning

## Verdict

**Model not yet trusted.** Out of sample it does not clear the gate (Brier skill > 0 and AUC CI above 0.5), so read the probabilities as a hypothesis ranking, not an edge.

- Reversal up = a weekly high reaches entry + 2R before a weekly close below the accumulation low, within 13 weeks. Base rate: **33%** of 4515 past events.
- Champion: boosted_trees. Walk-forward 2021–2026 (n=2438): Brier skill -0.020, AUC 0.573 (90% CI 0.505–0.628), top-fifth success 48% vs bottom-fifth 30%.
- Every model: logistic skill -0.103 AUC 0.496 · boosted_trees skill -0.020 AUC 0.573

## This week's accumulation flags (9)

| # | stock | P(reversal) | group | close | stop (window low) | for | against | tags |
|---|---|---|---|---|---|---|---|---|
| 1 | TWLO | 31% | IGV (neutral) | 188.73 | 170.43 (10%) | weekly RSI; 40-week average slope; upper wick share | equal weight vs SPY (13w); distance to the Trend line (ATR); SPY above its 40-week average |  |
| 2 | CTVA | 30% | XLB (bullish) | 8.17 | 7.82 (4%) | stop distance (ATR); upper wick share; SPY 13-week return | equal weight vs SPY (13w); close location in the week's range; SPY above its 40-week average | gate open 2y low |
| 3 | DDOG | 30% | IGV (neutral) | 186.54 | 149.84 (20%) | weekly RSI; 40-week average slope; SPY 13-week return | equal weight vs SPY (13w); distance to the Trend line (ATR); SPY above its 40-week average | held before |
| 4 | FHB | 30% | KRE (bearish) | 22.59 | 22.08 (2%) | candle body (weekly ATR); SPY 13-week return; stop distance (ATR) | equal weight vs SPY (13w); close location in the week's range; SPY above its 40-week average | holdout symbol |
| 5 | FFIV | 30% | XLK (basing) | 395.90 | 299.24 (24%) | weekly RSI; close location in the week's range; week range (weekly ATR) | above the 40-week average; stop distance (ATR); distance to the Trend line (ATR) | gate open holdout symbol held before |
| 6 | LOPE | 30% | XLY (bullish) | 112.79 | 107.97 (4%) | stop distance (ATR); SPY 13-week return; distance to the Trend line (ATR) | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share | gate open holdout symbol 2y low |
| 7 | ORCL | 30% | IGV (neutral) | 97.52 | 96.66 (1%) | stop distance (ATR); candle body (weekly ATR); SPY 13-week return | close location in the week's range; equal weight vs SPY (13w); SPY above its 40-week average | 2y low held before |
| 8 | QDEL | 30% | IHI (bullish) | 8.92 | 7.98 (11%) | stop distance (ATR); SPY 13-week return; upper wick share | equal weight vs SPY (13w); 40-week average slope; SPY above its 40-week average | gate open 2y low held before |
| 9 | STRA | 30% | XLY (bullish) | 51.70 | 49.87 (4%) | stop distance (ATR); distance to the Trend line (ATR); SPY 13-week return | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share | gate open 2y low |

## Macro landscape this week

| measure | now | percentile vs past events | model weight (per SD) |
|---|---|---|---|
| SPY 13-week return | -0.0547 | 26% | -0.330 |
| 10-year yield 13-week change | 0.238 | 63% | -0.255 |
| SPY above its 40-week average | 0 | 0% | +0.238 |
| copper/gold 13-week change | 0.000483 | 67% | +0.230 |
| share of stocks printing a red accumulation bar | 0.0142 | 42% | +0.191 |
| share of stocks above 40w avg | 0.502 | 48% | -0.189 |
| VIX / VIX3M (backwardation > 1) | 0.961 | 66% | +0.158 |
| equal weight vs SPY (13w) | 0.0616 | 100% | -0.158 |
| small caps vs SPY (13w) | -0.0144 | 55% | +0.150 |
| SPY 4-week return | -0.00981 | 49% | +0.131 |
| 10y - 3m curve | 0.804 | 50% | -0.097 |
| SPY drawdown from its 52-week high | -0.0685 | 40% | -0.093 |
| SPY 40-week average slope | 0.0289 | 44% | -0.063 |
| VIX 4-week change | -3.97 | 10% | -0.052 |
| dollar 13-week change | 0.0687 | 94% | +0.032 |
| credit (HYG/IEF) 13-week change | -0.021 | 30% | -0.015 |
| VIX | 21.7 | 61% | -0.009 |
| VIX 52-week percentile | 0.846 | 62% | +0.006 |

## What it has learned (discovery, all resolved events)

One condition vs the rest. Stable = gap ≥ 3 pts, week-cluster 90% CI excludes 0, same sign in both halves, each side ≥ 15%. With ~102 conditions some pass by luck: only the forward record below can confirm.

| condition | kind | n on | success on | rest | gap (pts) | 90% CI | halves | stable |
|---|---|---|---|---|---|---|---|---|
| above the 40-week average | chart | 27 | 7% | 33% | -26.0 | -34.7 to -15.9 | -29.0 / -21.1 |  |
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | macro | 1519 | 45% | 28% | +17.0 | +9.3 to +24.1 | +18.8 / +14.9 | yes |
| share of stocks printing a red accumulation bar: high third (≥ 0.0292) | macro | 1513 | 43% | 29% | +14.2 | +6.2 to +21.2 | +18.0 / +11.7 | yes |
| SPY 13-week return: low third (≤ -0.0441) | macro | 1513 | 41% | 29% | +11.4 | +3.3 to +19.8 | +16.1 / +7.2 | yes |
| VIX: high third (≥ 23.4) | macro | 1507 | 41% | 29% | +11.3 | +3.2 to +19.8 | +14.2 / +9.3 | yes |
| Matrix divergence paired | chart | 58 | 22% | 33% | -11.0 | -20.3 to -1.9 | -4.0 / -15.3 |  |
| Signals trigger paired | chart | 114 | 23% | 34% | -10.7 | -17.7 to -3.9 | -11.6 / -9.9 |  |
| copper/gold 13-week change: low third (≤ -0.079) | macro | 1505 | 40% | 30% | +10.5 | +3.2 to +17.8 | +13.8 / +5.9 | yes |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | macro | 1523 | 40% | 30% | +10.0 | +1.8 to +18.6 | +15.7 / +5.6 | yes |
| 10-year yield 13-week change: low third (≤ -0.146) | macro | 1508 | 39% | 30% | +9.1 | +1.2 to +17.1 | +13.7 / +1.9 | yes |
| VIX 52-week percentile: high third (≥ 0.865) | macro | 1554 | 39% | 30% | +8.4 | +0.5 to +16.8 | +14.7 / +2.6 | yes |
| group stage-2 breadth: high third (≥ 0.4) | chart | 1506 | 28% | 36% | -8.4 | -13.3 to -3.4 | -9.0 / -8.4 | yes |
| SPY drawdown from its 52-week high: high third (≥ -0.0248) | macro | 1538 | 28% | 36% | -8.3 | -13.8 to -2.9 | -13.1 / -3.6 | yes |
| 10y - 3m curve: high third (≥ 1.37) | macro | 1507 | 28% | 36% | -8.2 | -13.5 to -2.6 | -6.7 / -19.9 | yes |
| share of stocks above 40w avg: low third (≤ 0.409) | macro | 1548 | 39% | 30% | +8.2 | -0.6 to +17.1 | +11.8 / +4.8 |  |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0167) | macro | 1507 | 39% | 31% | +8.1 | +0.4 to +16.1 | +10.7 / +4.2 | yes |
| group stage-2 breadth: low third (≤ 0.164) | chart | 1507 | 39% | 31% | +8.0 | +0.5 to +14.5 | +9.7 / +6.5 | yes |
| SPY above its 40-week average | macro | 2664 | 30% | 38% | -8.0 | -15.9 to -0.2 | -8.8 / -7.2 | yes |
| group accumulation breadth: high third (≥ 0.25) | chart | 1567 | 38% | 31% | +7.4 | +1.2 to +13.8 | +4.4 / +10.5 | yes |
| share of stocks above 40w avg: high third (≥ 0.585) | macro | 1508 | 28% | 36% | -7.3 | -12.6 to -2.0 | -7.2 / -8.9 | yes |

## Frozen findings and their forward record

| condition | direction | frozen | discovery gap | forward n | forward gap | p (one-sided) | status |
|---|---|---|---|---|---|---|---|
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | more reversals | 2026-12-04 | +17.0 | 0 | – | – | tracking (0/150 forward events) |
| share of stocks printing a red accumulation bar: high third (≥ 0.0292) | more reversals | 2026-12-04 | +14.2 | 0 | – | – | tracking (0/150 forward events) |
| SPY 13-week return: low third (≤ -0.0441) | more reversals | 2026-12-04 | +11.4 | 0 | – | – | tracking (0/150 forward events) |
| VIX: high third (≥ 23.4) | more reversals | 2026-12-04 | +11.3 | 0 | – | – | tracking (0/150 forward events) |
| copper/gold 13-week change: low third (≤ -0.079) | more reversals | 2026-12-04 | +10.5 | 0 | – | – | tracking (0/150 forward events) |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | more reversals | 2026-12-04 | +10.0 | 0 | – | – | tracking (0/150 forward events) |
| 10-year yield 13-week change: low third (≤ -0.146) | more reversals | 2026-12-04 | +9.1 | 0 | – | – | tracking (0/150 forward events) |
| VIX 52-week percentile: high third (≥ 0.865) | more reversals | 2026-12-04 | +8.4 | 0 | – | – | tracking (0/150 forward events) |
| group stage-2 breadth: high third (≥ 0.4) | fewer reversals | 2026-12-04 | -8.4 | 0 | – | – | tracking (0/150 forward events) |

## Strongest model weights (logistic, per standard deviation)

| feature | kind | weight |
|---|---|---|
| close location in the week's range | chart | +0.397 |
| SPY 13-week return | macro | -0.330 |
| stop distance (ATR) | chart | -0.275 |
| 10-year yield 13-week change | macro | -0.255 |
| SPY above its 40-week average | macro | +0.238 |
| copper/gold 13-week change | macro | +0.230 |
| distance to the Trend line (ATR) | chart | -0.212 |
| candle body (weekly ATR) | chart | -0.193 |
| share of stocks printing a red accumulation bar | macro | +0.191 |
| share of stocks above 40w avg | macro | -0.189 |
| weekly RSI | chart | +0.185 |
| VIX / VIX3M (backwardation > 1) | macro | +0.158 |

## Live record (predictions logged before their outcomes)

9 predictions logged; none resolved yet (each takes up to 13 weeks).

_Selection aid, not advice. Past events use today's S&P 1500 members (survivorship), and the history was already used by earlier IFI tests, so walk-forward numbers are hypothesis-grade. The live record is the test that counts. R007 sets S3 and E are held out of all learning until T2 is done._
