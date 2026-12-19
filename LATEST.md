# IFI reversal learner · week ending 2026-12-18

_Run 2026-12-19 19:59 UTC · model d62a0740a52d · 1481 stocks read · 4555 resolved past events to learn from · missing data: 11_

- embargo: 272 symbols of R007 sets S3+E kept out of learning

## Verdict

**Model not yet trusted.** Out of sample it does not clear the gate (Brier skill > 0 and AUC CI above 0.5), so read the probabilities as a hypothesis ranking, not an edge.

- Reversal up = a weekly high reaches entry + 2R before a weekly close below the accumulation low, within 13 weeks. Base rate: **33%** of 4555 past events.
- Champion: boosted_trees. Walk-forward 2021–2026 (n=2470): Brier skill -0.015, AUC 0.575 (90% CI 0.512–0.635), top-fifth success 48% vs bottom-fifth 30%.
- Every model: logistic skill -0.101 AUC 0.497 · boosted_trees skill -0.015 AUC 0.575

## Watchlist: next check box

| stock | close | stop | W (buyers defending) | defending bar | confirmation / monthly | note |
|---|---|---|---|---|---|---|
| CTVA | 7.73 | 7.82 | **invalidated**: weekly close 7.73 below the stop 7.82 | not this week (vol 0.9× avg; 0 since window start) |  | buyers defending $7-8; is the sell-off justified |
| QDEL | 8.17 | 7.98 | **new low**: lowest low of the window this week (6.71) | not this week (vol 2.8× avg; 1 since window start, last 2026-12-04) |  | JPM Underweight, target cut 12 -> 9 (~Dec 7) |
| STRA | 52.38 | 49.87 | **new low**: lowest low of the window this week (48.65) | **yes this week** (vol 1.2× avg; 2 since window start, last 2026-12-18) | 2026-11: not met, red (73.93 → 50.79), volume 8.95M; month to date: green so far (50.80 → 52.38), volume 4.57M of 3.9M | de-rating after the Nov 5 reset |
| FHB | 20.89 | 22.08 | **invalidated**: weekly close 20.89 below the stop 22.08 | not this week (vol 1.9× avg; 0 since window start) |  | R007 holdout symbol: read forward bars only |
| ORCL | 120.46 | 96.66 | **bounce**: peak 121.47; no pullback of 0.5 ATR yet (a dip to 112.71 starts the second leg) | **yes this week** (vol 2.0× avg; 1 since window start, last 2026-12-18) | **not confirmed**: week 2026-12-11: 94.46 → 97.18 (green), prior close 97.52, prior high 112.39, volume 1.0× avg | buyers defending since accumulation completed; needs confirmation by Dec 11 |
| DDOG | 203.12 | 149.84 | **W complete**: closed 203.12 above the middle peak 198.80 in week 2026-12-18; higher low 163.21 vs 149.84 | **yes this week** (vol 1.4× avg; 2 since window start, last 2026-12-18) | **confirmed (strong)**: week 2026-12-18: 165.35 → 203.12 (green), prior close 165.35, prior high 195.22, volume 1.4× avg (needs ≥ 1×) | Dec 11 sell pressure contained (higher low 163.21); Dec 18 close + volume decide the extension |
| PIPR | 55.01 | 56.27 | **invalidated**: weekly close 55.01 below the stop 56.27 | not this week (vol 1.2× avg; 0 since window start) | **not confirmed**: week 2026-12-18: 57.24 → 55.01 (red), prior close 56.30, prior high 62.04, volume 1.2× avg, 4.23M shares (needs ≥ 2.3M), level 56.3 not cleared | EOW watch: green weekly close above 56.30 on volume > 2.3M |
| IREN | 14.18 | 0.00 |  | **yes this week** (vol 1.5× avg; 1 since window start, last 2026-12-18) | **confirmed**: week 2026-12-18: 12.02 → 14.18 (green), prior close 12.06, prior high 14.53, volume 1.5× avg, 417.54M shares (needs ≥ 280M) | EOW watch: green weekly candle on >= 280M shares (owner, Dec 16) |

## This week's accumulation flags (34)

| # | stock | P(reversal) | group | close | stop (window low) | for | against | tags |
|---|---|---|---|---|---|---|---|---|
| 1 | FHN | 32% | KRE (bearish) | 20.19 | 19.49 (3%) | group accumulation breadth; SPY 4-week return; candle body (weekly ATR) | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share |  |
| 2 | CI | 32% | IHF (bullish) | 254.72 | 242.75 (5%) | candle body (weekly ATR); SPY 4-week return; VIX 4-week change | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share | gate open |
| 3 | ONB | 32% | KRE (bearish) | 21.10 | 20.20 (4%) | candle body (weekly ATR); group accumulation breadth; SPY 4-week return | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share | holdout symbol |
| 4 | AX | 32% | KRE (bearish) | 80.82 | 74.76 (7%) | close location in the week's range; group accumulation breadth; SPY 4-week return | equal weight vs SPY (13w); SPY above its 40-week average; stop distance (ATR) |  |
| 5 | ZION | 32% | KRE (bearish) | 55.60 | 53.09 (5%) | close location in the week's range; group accumulation breadth; SPY 4-week return | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share |  |
| 6 | CFG | 32% | KRE (bearish) | 54.71 | 52.53 (4%) | group accumulation breadth; SPY 4-week return; VIX 4-week change | equal weight vs SPY (13w); SPY above its 40-week average; VIX / VIX3M (backwardation > 1) |  |
| 7 | CUBI | 32% | KRE (bearish) | 70.86 | 67.40 (5%) | group accumulation breadth; SPY 4-week return; weekly RSI | equal weight vs SPY (13w); SPY above its 40-week average; distance to the Trend line (ATR) |  |
| 8 | COF | 32% | XLF (neutral) | 170.95 | 162.32 (5%) | close location in the week's range; SPY 4-week return; VIX 4-week change | equal weight vs SPY (13w); SPY above its 40-week average; VIX / VIX3M (backwardation > 1) |  |
| 9 | EWBC | 32% | KRE (bearish) | 113.71 | 107.86 (5%) | close location in the week's range; group accumulation breadth; SPY 4-week return | equal weight vs SPY (13w); SPY above its 40-week average; distance to the Trend line (ATR) |  |
| 10 | BFH | 32% | XLF (neutral) | 84.83 | 80.21 (5%) | close location in the week's range; SPY 4-week return; VIX 4-week change | equal weight vs SPY (13w); SPY above its 40-week average; distance to the Trend line (ATR) | holdout symbol |
| 11 | KEY | 32% | KRE (bearish) | 17.91 | 17.16 (4%) | group accumulation breadth; SPY 4-week return; VIX 4-week change | equal weight vs SPY (13w); SPY above its 40-week average; VIX / VIX3M (backwardation > 1) |  |
| 12 | HBAN | 32% | KRE (bearish) | 13.23 | 12.54 (5%) | close location in the week's range; group accumulation breadth; SPY 4-week return | equal weight vs SPY (13w); SPY above its 40-week average; VIX / VIX3M (backwardation > 1) |  |
| 13 | SFBS | 32% | KRE (bearish) | 34.65 | 33.28 (4%) | candle body (weekly ATR); group accumulation breadth; SPY 4-week return | equal weight vs SPY (13w); SPY above its 40-week average; close location in the week's range |  |
| 14 | ROST | 32% | XRT (basing) | 199.29 | 189.17 (5%) | close location in the week's range; SPY 4-week return; weekly RSI | equal weight vs SPY (13w); SPY above its 40-week average; distance to the Trend line (ATR) | gate open |
| 15 | PNFP | 32% | KRE (bearish) | 84.40 | 80.75 (4%) | group accumulation breadth; SPY 4-week return; candle body (weekly ATR) | equal weight vs SPY (13w); SPY above its 40-week average; upper wick share | 2y low held before |

_+19 more in candidates.csv_

## Macro landscape this week

| measure | now | percentile vs past events | model weight (per SD) |
|---|---|---|---|
| SPY 13-week return | -0.045 | 33% | -0.334 |
| 10-year yield 13-week change | -0.019 | 41% | -0.256 |
| SPY above its 40-week average | 0 | 0% | +0.244 |
| copper/gold 13-week change | -0.021 | 53% | +0.224 |
| share of stocks above 40w avg | 0.402 | 31% | -0.213 |
| share of stocks printing a red accumulation bar | 0.0439 | 80% | +0.194 |
| equal weight vs SPY (13w) | 0.0607 | 99% | -0.170 |
| small caps vs SPY (13w) | -0.0166 | 53% | +0.160 |
| VIX / VIX3M (backwardation > 1) | 0.857 | 24% | +0.153 |
| SPY 4-week return | 0.0545 | 97% | +0.129 |
| SPY drawdown from its 52-week high | -0.0694 | 39% | -0.098 |
| 10y - 3m curve | 0.689 | 45% | -0.089 |
| SPY 40-week average slope | 0.0266 | 41% | -0.057 |
| VIX 4-week change | -18.5 | 0% | -0.051 |
| dollar 13-week change | 0.074 | 95% | +0.020 |
| VIX | 17.4 | 40% | -0.014 |
| credit (HYG/IEF) 13-week change | -0.0333 | 22% | -0.002 |
| VIX 52-week percentile | 0.462 | 29% | +0.001 |

## What it has learned (discovery, all resolved events)

One condition vs the rest. Stable = gap ≥ 3 pts, week-cluster 90% CI excludes 0, same sign in both halves, each side ≥ 15%. With ~102 conditions some pass by luck: only the forward record below can confirm.

| condition | kind | n on | success on | rest | gap (pts) | 90% CI | halves | stable |
|---|---|---|---|---|---|---|---|---|
| above the 40-week average | chart | 27 | 7% | 33% | -25.9 | -34.4 to -16.2 | -28.9 / -21.0 |  |
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | macro | 1534 | 44% | 27% | +16.9 | +9.5 to +24.3 | +18.7 / +14.8 | yes |
| share of stocks printing a red accumulation bar: high third (≥ 0.0291) | macro | 1549 | 42% | 29% | +13.1 | +4.1 to +21.3 | +18.0 / +9.8 | yes |
| VIX: high third (≥ 23.4) | macro | 1522 | 41% | 29% | +11.3 | +2.9 to +20.5 | +14.1 / +9.4 | yes |
| Matrix divergence paired | chart | 59 | 22% | 33% | -11.2 | -20.0 to +0.2 | -3.8 / -15.6 |  |
| SPY 13-week return: low third (≤ -0.0446) | macro | 1520 | 40% | 29% | +11.0 | +2.7 to +19.9 | +15.5 / +7.1 | yes |
| Signals trigger paired | chart | 114 | 23% | 33% | -10.6 | -17.5 to -3.4 | -11.4 / -9.7 |  |
| copper/gold 13-week change: low third (≤ -0.0789) | macro | 1521 | 40% | 30% | +10.6 | +2.8 to +18.2 | +13.8 / +6.1 | yes |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | macro | 1535 | 40% | 30% | +10.1 | +1.5 to +18.9 | +15.7 / +5.7 | yes |
| 10-year yield 13-week change: low third (≤ -0.139) | macro | 1529 | 39% | 30% | +9.2 | +1.8 to +17.7 | +13.8 / +2.4 | yes |
| group stage-2 breadth: high third (≥ 0.395) | chart | 1520 | 27% | 36% | -8.5 | -13.8 to -3.7 | -8.8 / -9.0 | yes |
| VIX 52-week percentile: high third (≥ 0.865) | macro | 1568 | 39% | 30% | +8.4 | +0.2 to +16.2 | +14.7 / +2.6 | yes |
| 10y - 3m curve: high third (≥ 1.36) | macro | 1524 | 28% | 36% | -8.3 | -13.7 to -2.3 | -6.9 / -19.9 | yes |
| SPY drawdown from its 52-week high: high third (≥ -0.0248) | macro | 1553 | 28% | 36% | -8.3 | -14.0 to -2.5 | -13.0 / -3.6 | yes |
| share of stocks above 40w avg: low third (≤ 0.408) | macro | 1560 | 38% | 30% | +8.1 | -0.2 to +17.2 | +11.7 / +4.8 |  |
| group stage-2 breadth: low third (≤ 0.164) | chart | 1521 | 38% | 30% | +8.0 | +1.2 to +15.3 | +9.8 / +6.3 | yes |
| SPY above its 40-week average | macro | 2684 | 30% | 38% | -7.9 | -15.5 to -0.4 | -8.8 / -7.2 | yes |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0168) | macro | 1522 | 38% | 30% | +7.9 | -0.1 to +15.6 | +10.7 / +3.4 |  |
| group accumulation breadth: high third (≥ 0.25) | chart | 1582 | 38% | 30% | +7.6 | +0.6 to +14.1 | +4.5 / +10.9 | yes |
| share of stocks printing a red accumulation bar: low third (≤ 0.0104) | macro | 1521 | 28% | 36% | -7.6 | -13.5 to -1.3 | -10.9 / -4.4 | yes |

## Frozen findings and their forward record

| condition | direction | frozen | discovery gap | forward n | forward gap | p (one-sided) | status |
|---|---|---|---|---|---|---|---|
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | more reversals | 2026-12-04 | +17.0 | 1 | – | – | tracking (1/150 forward events) |
| share of stocks printing a red accumulation bar: high third (≥ 0.0292) | more reversals | 2026-12-04 | +14.2 | 1 | – | – | tracking (1/150 forward events) |
| SPY 13-week return: low third (≤ -0.0441) | more reversals | 2026-12-04 | +11.4 | 1 | – | – | tracking (1/150 forward events) |
| VIX: high third (≥ 23.4) | more reversals | 2026-12-04 | +11.3 | 1 | – | – | tracking (1/150 forward events) |
| copper/gold 13-week change: low third (≤ -0.079) | more reversals | 2026-12-04 | +10.5 | 1 | – | – | tracking (1/150 forward events) |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | more reversals | 2026-12-04 | +10.0 | 1 | – | – | tracking (1/150 forward events) |
| 10-year yield 13-week change: low third (≤ -0.146) | more reversals | 2026-12-04 | +9.1 | 1 | – | – | tracking (1/150 forward events) |
| VIX 52-week percentile: high third (≥ 0.865) | more reversals | 2026-12-04 | +8.4 | 1 | – | – | tracking (1/150 forward events) |
| group stage-2 breadth: high third (≥ 0.4) | fewer reversals | 2026-12-04 | -8.4 | 1 | – | – | tracking (1/150 forward events) |
| 10y - 3m curve: high third (≥ 1.37) | fewer reversals | 2026-12-04 | -8.2 | 1 | – | – | tracking (1/150 forward events) |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0167) | more reversals | 2026-12-04 | +8.1 | 1 | – | – | tracking (1/150 forward events) |
| SPY above its 40-week average | fewer reversals | 2026-12-04 | -8.0 | 1 | – | – | tracking (1/150 forward events) |
| group accumulation breadth: high third (≥ 0.25) | more reversals | 2026-12-04 | +7.4 | 1 | – | – | tracking (1/150 forward events) |
| share of stocks above 40w avg: high third (≥ 0.585) | fewer reversals | 2026-12-04 | -7.3 | 1 | – | – | tracking (1/150 forward events) |

## Strongest model weights (logistic, per standard deviation)

| feature | kind | weight |
|---|---|---|
| close location in the week's range | chart | +0.407 |
| SPY 13-week return | macro | -0.334 |
| stop distance (ATR) | chart | -0.258 |
| 10-year yield 13-week change | macro | -0.256 |
| SPY above its 40-week average | macro | +0.244 |
| copper/gold 13-week change | macro | +0.224 |
| distance to the Trend line (ATR) | chart | -0.218 |
| share of stocks above 40w avg | macro | -0.213 |
| candle body (weekly ATR) | chart | -0.202 |
| share of stocks printing a red accumulation bar | macro | +0.194 |
| weekly RSI | chart | +0.194 |
| equal weight vs SPY (13w) | macro | -0.170 |

## Live record (predictions logged before their outcomes)

6 of 47 logged predictions resolved: success 0% vs mean predicted 31%; Brier skill vs base rate +0.156; AUC – (shown from 50 resolved); mean R -1.64.

_Selection aid, not advice. Past events use today's S&P 1500 members (survivorship), and the history was already used by earlier IFI tests, so walk-forward numbers are hypothesis-grade. The live record is the test that counts. R007 sets S3 and E are held out of all learning until T2 is done._
