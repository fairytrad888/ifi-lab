# IFI reversal learner · week ending 2026-12-11

_Run 2026-12-13 06:38 UTC · model d62a0740a52d · 1477 stocks read · 4528 resolved past events to learn from · missing data: 12_

- embargo: 272 symbols of R007 sets S3+E kept out of learning

## Verdict

**Model not yet trusted.** Out of sample it does not clear the gate (Brier skill > 0 and AUC CI above 0.5), so read the probabilities as a hypothesis ranking, not an edge.

- Reversal up = a weekly high reaches entry + 2R before a weekly close below the accumulation low, within 13 weeks. Base rate: **33%** of 4528 past events.
- Champion: boosted_trees. Walk-forward 2021–2026 (n=2448): Brier skill -0.022, AUC 0.571 (90% CI 0.508–0.630), top-fifth success 47% vs bottom-fifth 30%.
- Every model: logistic skill -0.102 AUC 0.496 · boosted_trees skill -0.022 AUC 0.571

## Watchlist: next check box

| stock | close | stop | W (buyers defending) | defending bar | confirmation / monthly | note |
|---|---|---|---|---|---|---|
| CTVA | 7.75 | 7.82 | **invalidated**: weekly close 7.75 below the stop 7.82 | not this week (vol 0.8× avg; 0 since window start) |  | buyers defending $7-8; is the sell-off justified |
| QDEL | 8.03 | 7.98 | **new low**: lowest low of the window this week (7.31) | not this week (vol 1.8× avg; 1 since window start, last 2026-12-04) |  | JPM Underweight, target cut 12 -> 9 (~Dec 7) |
| STRA | 49.12 | 49.87 | **invalidated**: weekly close 49.12 below the stop 49.87 | not this week (vol 0.8× avg; 1 since window start, last 2026-11-13) | 2026-11: not met, red (73.93 → 50.79), volume 8.95M; month to date: red so far (50.80 → 49.12), volume 2.68M of 3.9M | de-rating after the Nov 5 reset |
| FHB | 21.51 | 22.08 | **invalidated**: weekly close 21.51 below the stop 22.08 | not this week (vol 2.2× avg; 0 since window start) |  | R007 holdout symbol: read forward bars only |
| ORCL | 97.18 | 96.66 | **new low**: lowest low of the window this week (92.27) | not this week (vol 1.0× avg; 0 since window start) | **not confirmed**: week 2026-12-11: 94.46 → 97.18 (green), prior close 97.52, prior high 112.39 | buyers defending since accumulation completed; needs confirmation by Dec 11 |
| DDOG | 165.35 | 149.84 | **higher low forming**: L1 149.84 → peak 198.80 → L2 163.21 (+8.9%); turn-up needs a close above 195.22 | not this week (vol 1.9× avg; 1 since window start, last 2026-12-04) | **not confirmed**: week 2026-12-11: 184.00 → 165.35 (red), prior close 186.54, prior high 198.80 | buyers defending since accumulation completed; needs confirmation by Dec 11 |

## This week's accumulation flags (4)

| # | stock | P(reversal) | group | close | stop (window low) | for | against | tags |
|---|---|---|---|---|---|---|---|---|
| 1 | CENTA | 31% | XLP (bullish) | 31.44 | 30.43 (3%) | SPY 13-week return; stop distance (ATR); upper wick share | equal weight vs SPY (13w); SPY above its 40-week average; green accumulation bar paired | gate open |
| 2 | FLG | 31% | KRE (bearish) | 9.13 | 9.12 (0%) | candle body (weekly ATR); stop distance (ATR); distance to the Trend line (ATR) | close location in the week's range; equal weight vs SPY (13w); Signals trigger paired | holdout symbol |
| 3 | HUBG | 31% | IYT (bullish) | 20.76 | 19.57 (6%) | distance to the Trend line (ATR); SPY 13-week return; stop distance (ATR) | equal weight vs SPY (13w); weekly RSI; SPY above its 40-week average | gate open 2y low |
| 4 | PIPR | 31% | KCE (bearish) | 56.30 | 56.27 (0%) | candle body (weekly ATR); stop distance (ATR); SPY 13-week return | close location in the week's range; equal weight vs SPY (13w); SPY above its 40-week average | held before |

## Macro landscape this week

| measure | now | percentile vs past events | model weight (per SD) |
|---|---|---|---|
| SPY 13-week return | -0.0772 | 18% | -0.332 |
| 10-year yield 13-week change | -0.092 | 36% | -0.253 |
| SPY above its 40-week average | 0 | 0% | +0.246 |
| copper/gold 13-week change | -0.00535 | 64% | +0.228 |
| share of stocks above 40w avg | 0.41 | 34% | -0.201 |
| share of stocks printing a red accumulation bar | 0.0603 | 88% | +0.191 |
| equal weight vs SPY (13w) | 0.0687 | 100% | -0.164 |
| VIX / VIX3M (backwardation > 1) | 0.96 | 64% | +0.156 |
| small caps vs SPY (13w) | -0.0125 | 57% | +0.152 |
| SPY 4-week return | -0.0651 | 18% | +0.130 |
| SPY drawdown from its 52-week high | -0.0977 | 28% | -0.095 |
| 10y - 3m curve | 0.638 | 44% | -0.094 |
| SPY 40-week average slope | 0.0272 | 41% | -0.059 |
| VIX 4-week change | 3.95 | 65% | -0.053 |
| dollar 13-week change | 0.0748 | 95% | +0.024 |
| VIX | 23.2 | 66% | -0.009 |
| credit (HYG/IEF) 13-week change | -0.0392 | 22% | -0.007 |
| VIX 52-week percentile | 0.846 | 62% | +0.006 |

## What it has learned (discovery, all resolved events)

One condition vs the rest. Stable = gap ≥ 3 pts, week-cluster 90% CI excludes 0, same sign in both halves, each side ≥ 15%. With ~102 conditions some pass by luck: only the forward record below can confirm.

| condition | kind | n on | success on | rest | gap (pts) | 90% CI | halves | stable |
|---|---|---|---|---|---|---|---|---|
| above the 40-week average | chart | 27 | 7% | 33% | -26.0 | -33.7 to -15.8 | -29.0 / -21.1 |  |
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | macro | 1525 | 44% | 28% | +17.0 | +8.6 to +23.6 | +18.8 / +14.8 | yes |
| share of stocks printing a red accumulation bar: high third (≥ 0.0291) | macro | 1535 | 42% | 29% | +13.2 | +5.0 to +20.1 | +18.3 / +9.8 | yes |
| VIX: high third (≥ 23.4) | macro | 1513 | 41% | 29% | +11.3 | +3.3 to +18.4 | +14.2 / +9.2 | yes |
| SPY 13-week return: low third (≤ -0.0446) | macro | 1510 | 41% | 30% | +11.0 | +2.1 to +18.2 | +15.6 / +6.9 | yes |
| Matrix divergence paired | chart | 58 | 22% | 33% | -10.9 | -21.0 to -0.2 | -3.9 / -15.2 |  |
| Signals trigger paired | chart | 114 | 23% | 33% | -10.7 | -17.7 to -3.5 | -11.5 / -9.8 |  |
| copper/gold 13-week change: low third (≤ -0.0789) | macro | 1515 | 40% | 30% | +10.6 | +3.5 to +17.9 | +14.0 / +6.0 | yes |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | macro | 1526 | 40% | 30% | +10.0 | +1.5 to +17.0 | +15.7 / +5.5 | yes |
| 10-year yield 13-week change: low third (≤ -0.146) | macro | 1510 | 39% | 30% | +9.1 | +1.8 to +16.6 | +13.7 / +2.0 | yes |
| group stage-2 breadth: high third (≥ 0.4) | chart | 1511 | 28% | 36% | -8.5 | -13.2 to -3.6 | -9.0 / -8.8 | yes |
| VIX 52-week percentile: high third (≥ 0.865) | macro | 1559 | 39% | 30% | +8.4 | +0.5 to +15.4 | +14.7 / +2.6 | yes |
| SPY drawdown from its 52-week high: high third (≥ -0.0248) | macro | 1543 | 28% | 36% | -8.3 | -13.4 to -2.6 | -13.1 / -3.6 | yes |
| 10y - 3m curve: high third (≥ 1.37) | macro | 1512 | 28% | 36% | -8.3 | -13.7 to -2.1 | -6.8 / -19.9 | yes |
| share of stocks above 40w avg: low third (≤ 0.409) | macro | 1551 | 39% | 30% | +8.1 | -0.5 to +16.5 | +11.8 / +4.7 |  |
| group stage-2 breadth: low third (≤ 0.164) | chart | 1510 | 39% | 31% | +8.0 | +1.1 to +14.3 | +9.7 / +6.4 | yes |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0168) | macro | 1513 | 39% | 31% | +8.0 | +0.3 to +16.3 | +10.9 / +3.6 | yes |
| SPY above its 40-week average | macro | 2668 | 30% | 38% | -7.9 | -14.8 to +0.2 | -8.9 / -7.0 |  |
| group accumulation breadth: high third (≥ 0.25) | chart | 1567 | 38% | 31% | +7.6 | +1.2 to +14.0 | +4.6 / +10.7 | yes |
| share of stocks above 40w avg: high third (≥ 0.585) | macro | 1510 | 28% | 36% | -7.4 | -12.3 to -1.7 | -7.3 / -9.0 | yes |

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
| 10y - 3m curve: high third (≥ 1.37) | fewer reversals | 2026-12-04 | -8.2 | 0 | – | – | tracking (0/150 forward events) |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0167) | more reversals | 2026-12-04 | +8.1 | 0 | – | – | tracking (0/150 forward events) |
| SPY above its 40-week average | fewer reversals | 2026-12-04 | -8.0 | 0 | – | – | tracking (0/150 forward events) |
| group accumulation breadth: high third (≥ 0.25) | more reversals | 2026-12-04 | +7.4 | 0 | – | – | tracking (0/150 forward events) |
| share of stocks above 40w avg: high third (≥ 0.585) | fewer reversals | 2026-12-04 | -7.3 | 0 | – | – | tracking (0/150 forward events) |

## Strongest model weights (logistic, per standard deviation)

| feature | kind | weight |
|---|---|---|
| close location in the week's range | chart | +0.411 |
| SPY 13-week return | macro | -0.332 |
| stop distance (ATR) | chart | -0.272 |
| 10-year yield 13-week change | macro | -0.253 |
| SPY above its 40-week average | macro | +0.246 |
| copper/gold 13-week change | macro | +0.228 |
| distance to the Trend line (ATR) | chart | -0.219 |
| share of stocks above 40w avg | macro | -0.201 |
| candle body (weekly ATR) | chart | -0.199 |
| weekly RSI | chart | +0.192 |
| share of stocks printing a red accumulation bar | macro | +0.191 |
| equal weight vs SPY (13w) | macro | -0.164 |

## Live record (predictions logged before their outcomes)

5 of 13 logged predictions resolved: success 0% vs mean predicted 30%; Brier skill vs base rate +0.163; AUC – (shown from 50 resolved); mean R -1.49.

_Selection aid, not advice. Past events use today's S&P 1500 members (survivorship), and the history was already used by earlier IFI tests, so walk-forward numbers are hypothesis-grade. The live record is the test that counts. R007 sets S3 and E are held out of all learning until T2 is done._
