# IFI reversal learner · week ending 2026-12-25

_Run 2026-12-26 20:26 UTC · model d62a0740a52d · 1482 stocks read · 4523 resolved past events to learn from · missing data: 9_

- embargo: 272 symbols of R007 sets S3+E kept out of learning

## Verdict

**Model not yet trusted.** Out of sample it does not clear the gate (Brier skill > 0 and AUC CI above 0.5), so read the probabilities as a hypothesis ranking, not an edge.

- Reversal up = a weekly high reaches entry + 2R before a weekly close below the accumulation low, within 13 weeks. Base rate: **33%** of 4523 past events.
- Champion: boosted_trees. Walk-forward 2021–2026 (n=2451): Brier skill -0.013, AUC 0.579 (90% CI 0.519–0.639), top-fifth success 48% vs bottom-fifth 30%.
- Every model: logistic skill -0.099 AUC 0.499 · boosted_trees skill -0.013 AUC 0.579

## Watchlist: next check box

| stock | close | stop | W (buyers defending) | defending bar | confirmation / monthly | note |
|---|---|---|---|---|---|---|
| CTVA | 7.73 | 7.82 | **invalidated**: weekly close 7.73 below the stop 7.82 | not this week (vol 0.4× avg; 0 since window start) |  | buyers defending $7-8; is the sell-off justified |
| QDEL | 8.42 | 7.98 | **no bounce**: best bounce 8.65, needs 8.76 (L1 + 1 ATR) | **yes this week** (vol 1.3× avg; 2 since window start, last 2026-12-25) |  | JPM Underweight, target cut 12 -> 9 (~Dec 7) |
| STRA | 50.85 | 49.87 | **no bounce**: best bounce 52.76, needs 54.94 (L1 + 1 ATR) | not this week (vol 0.5× avg; 2 since window start, last 2026-12-18) | 2026-11: not met, red (73.93 → 50.79), volume 8.95M; month to date: green so far (50.80 → 50.85), volume 5.35M of 3.9M | de-rating after the Nov 5 reset |
| FHB | 21.50 | 22.08 | **invalidated**: weekly close 21.50 below the stop 22.08 | not this week (vol 0.9× avg; 0 since window start) |  | R007 holdout symbol: read forward bars only |
| ORCL | 120.04 | 96.66 | **bounce**: peak 126.00; no pullback of 0.5 ATR yet (a dip to 117.34 starts the second leg) | not this week (vol 0.4× avg; 1 since window start, last 2026-12-18) | **not confirmed**: week 2026-12-11: 94.46 → 97.18 (green), prior close 97.52, prior high 112.39, volume 1.0× avg | buyers defending since accumulation completed; needs confirmation by Dec 11 |
| DDOG | 196.83 | 149.84 | **W complete**: closed 203.12 above the middle peak 198.80 in week 2026-12-18; higher low 163.21 vs 149.84 | not this week (vol 0.4× avg; 2 since window start, last 2026-12-18) | **confirmed (strong)**: week 2026-12-18: 165.35 → 203.12 (green), prior close 165.35, prior high 195.22, volume 1.4× avg (needs ≥ 1×) | Dec 11 sell pressure contained (higher low 163.21); Dec 18 close + volume decide the extension |
| PIPR | 54.98 | 56.27 | **invalidated**: weekly close 54.98 below the stop 56.27 | not this week (vol 0.6× avg; 0 since window start) | **not confirmed**: week 2026-12-18: 57.24 → 55.01 (red), prior close 56.30, prior high 62.04, volume 1.2× avg, 4.23M shares (needs ≥ 2.3M), level 56.3 not cleared | EOW watch: green weekly close above 56.30 on volume > 2.3M |
| IREN | 13.74 | 0.00 |  | not this week (vol 0.9× avg; 1 since window start, last 2026-12-18) | **confirmed**: week 2026-12-18: 12.02 → 14.18 (green), prior close 12.06, prior high 14.53, volume 1.5× avg, 418.11M shares (needs ≥ 280M) | EOW watch: green weekly candle on >= 280M shares (owner, Dec 16) |
| ALB | 82.71 | 76.34 |  | not this week (vol 0.6× avg; 1 since window start, last 2026-12-18) | IFI this week: none; recent: red bar 5w ago, green bar 4w ago, Sig△ 1w ago, A&D▲ 2w ago | lithium bottom thesis; daily pullback to 80-82 supported; weekly scorecard in IFI_Watchlist_Deeper_Analysis.md (owner, Dec 21) |

## This week's accumulation flags (33)

| # | stock | P(reversal) | group | close | stop (window low) | for | against | tags |
|---|---|---|---|---|---|---|---|---|
| 1 | BCC | 32% | ITB (bearish) | 55.60 | 54.08 (3%) | close location in the week's range; stop distance (ATR); SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); week range (weekly ATR) | 2y low held before |
| 2 | GIS | 32% | PBJ (bearish) | 30.93 | 29.49 (5%) | close location in the week's range; SPY above its 40-week average; 13-week return before | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share | 2y low |
| 3 | BOH | 32% | KRE (bearish) | 58.68 | 55.89 (5%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); weekly RSI | 2y low |
| 4 | FAF | 32% | KIE (bearish) | 59.95 | 57.05 (5%) | close location in the week's range; SPY above its 40-week average; weekly RSI | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); distance to the Trend line (ATR) | holdout symbol |
| 5 | GBCI | 32% | KRE (bearish) | 39.90 | 38.12 (4%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share | holdout symbol held before |
| 6 | UGI | 32% | XLU (bearish) | 32.81 | 30.88 (6%) | close location in the week's range; SPY above its 40-week average; SPY 13-week return | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); stop distance (ATR) |  |
| 7 | ABCB | 30% | KRE (bearish) | 69.58 | 68.10 (2%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share |  |
| 8 | CBT | 30% | XLB (bearish) | 63.22 | 61.67 (2%) | stop distance (ATR); SPY above its 40-week average; upper wick share | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); weekly RSI |  |
| 9 | AUB | 30% | KRE (bearish) | 32.80 | 31.16 (5%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share |  |
| 10 | COLB | 30% | KRE (bearish) | 25.84 | 24.80 (4%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share |  |
| 11 | CVBF | 30% | KRE (bearish) | 19.78 | 19.11 (3%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share | holdout symbol |
| 12 | FBP | 30% | KRE (bearish) | 21.52 | 20.90 (3%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); weekly RSI |  |
| 13 | FFBC | 30% | KRE (bearish) | 26.65 | 25.82 (3%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); week range (weekly ATR) | holdout symbol |
| 14 | FFIN | 30% | KRE (bearish) | 25.29 | 24.82 (2%) | distance to the Trend line (ATR); close location in the week's range; stop distance (ATR) | equal weight vs SPY (13w); weekly RSI; VIX / VIX3M (backwardation > 1) | 2y low |
| 15 | CBU | 30% | KRE (bearish) | 53.61 | 51.99 (3%) | close location in the week's range; group accumulation breadth; SPY above its 40-week average | equal weight vs SPY (13w); VIX / VIX3M (backwardation > 1); upper wick share | holdout symbol held before |

_+18 more in candidates.csv_

## Macro landscape this week

| measure | now | percentile vs past events | model weight (per SD) |
|---|---|---|---|
| SPY 13-week return | -0.0403 | 36% | -0.330 |
| 10-year yield 13-week change | -0.156 | 33% | -0.259 |
| SPY above its 40-week average | 1 | 41% | +0.248 |
| share of stocks above 40w avg | 0.443 | 41% | -0.224 |
| copper/gold 13-week change | -0.0346 | 48% | +0.222 |
| share of stocks printing a red accumulation bar | 0.0175 | 50% | +0.189 |
| equal weight vs SPY (13w) | 0.0753 | 100% | -0.170 |
| small caps vs SPY (13w) | -0.00933 | 60% | +0.163 |
| VIX / VIX3M (backwardation > 1) | 0.792 | 3% | +0.144 |
| SPY 4-week return | 0.0164 | 76% | +0.129 |
| SPY drawdown from its 52-week high | -0.053 | 49% | -0.107 |
| 10y - 3m curve | 0.698 | 45% | -0.086 |
| SPY 40-week average slope | 0.0265 | 41% | -0.054 |
| VIX 4-week change | -8.99 | 2% | -0.050 |
| dollar 13-week change | 0.037 | 74% | +0.014 |
| VIX 52-week percentile | 0.135 | 9% | +0.011 |
| credit (HYG/IEF) 13-week change | -0.027 | 25% | +0.011 |
| VIX | 14.8 | 20% | -0.009 |

## What it has learned (discovery, all resolved events)

One condition vs the rest. Stable = gap ≥ 3 pts, week-cluster 90% CI excludes 0, same sign in both halves, each side ≥ 15%. With ~102 conditions some pass by luck: only the forward record below can confirm.

| condition | kind | n on | success on | rest | gap (pts) | 90% CI | halves | stable |
|---|---|---|---|---|---|---|---|---|
| above the 40-week average | chart | 27 | 7% | 33% | -25.9 | -34.1 to -15.7 | -28.9 / -21.0 |  |
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | macro | 1524 | 44% | 27% | +17.0 | +9.3 to +23.7 | +18.6 / +15.2 | yes |
| share of stocks printing a red accumulation bar: high third (≥ 0.0291) | macro | 1528 | 42% | 29% | +13.0 | +4.1 to +19.5 | +17.6 / +10.1 | yes |
| VIX: high third (≥ 23.4) | macro | 1512 | 41% | 29% | +11.4 | +4.1 to +19.5 | +13.9 / +9.8 | yes |
| Matrix divergence paired | chart | 59 | 22% | 33% | -11.2 | -20.9 to +0.1 | -3.9 / -15.6 |  |
| SPY 13-week return: low third (≤ -0.0446) | macro | 1511 | 40% | 29% | +11.0 | +2.9 to +18.8 | +15.3 / +7.3 | yes |
| copper/gold 13-week change: low third (≤ -0.0776) | macro | 1509 | 40% | 30% | +10.6 | +2.4 to +17.6 | +13.7 / +6.2 | yes |
| Signals trigger paired | chart | 112 | 23% | 33% | -10.2 | -16.7 to -2.6 | -10.5 / -9.7 |  |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | macro | 1525 | 40% | 30% | +10.1 | +2.0 to +18.4 | +15.4 / +6.0 | yes |
| 10-year yield 13-week change: low third (≤ -0.139) | macro | 1517 | 39% | 30% | +9.3 | +1.1 to +16.6 | +13.7 / +2.6 | yes |
| group stage-2 breadth: high third (≥ 0.398) | chart | 1509 | 27% | 36% | -8.6 | -13.7 to -3.5 | -8.6 / -9.4 | yes |
| VIX 52-week percentile: high third (≥ 0.865) | macro | 1557 | 39% | 30% | +8.6 | +0.3 to +15.9 | +14.4 / +3.1 | yes |
| 10y - 3m curve: high third (≥ 1.36) | macro | 1513 | 28% | 36% | -8.3 | -13.9 to -2.4 | -7.0 / -19.7 | yes |
| share of stocks above 40w avg: low third (≤ 0.407) | macro | 1532 | 39% | 30% | +8.3 | -1.1 to +16.5 | +11.5 / +5.2 |  |
| SPY drawdown from its 52-week high: high third (≥ -0.0248) | macro | 1538 | 28% | 36% | -8.2 | -13.6 to -2.7 | -12.9 / -3.7 | yes |
| SPY above its 40-week average | macro | 2664 | 30% | 38% | -7.9 | -15.6 to -0.6 | -8.5 / -7.4 | yes |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0171) | macro | 1510 | 38% | 31% | +7.8 | -0.5 to +14.9 | +10.6 / +3.5 |  |
| group stage-2 breadth: low third (≤ 0.163) | chart | 1512 | 38% | 31% | +7.5 | +0.3 to +14.2 | +9.0 / +6.0 | yes |
| share of stocks printing a red accumulation bar: low third (≤ 0.0104) | macro | 1510 | 28% | 36% | -7.5 | -13.4 to -1.3 | -11.0 / -4.0 | yes |
| group accumulation breadth: low third (≤ 0.121) | chart | 1509 | 28% | 36% | -7.1 | -11.7 to -2.2 | -5.8 / -9.5 | yes |

## Frozen findings and their forward record

| condition | direction | frozen | discovery gap | forward n | forward gap | p (one-sided) | status |
|---|---|---|---|---|---|---|---|
| VIX / VIX3M (backwardation > 1): high third (≥ 0.963) | more reversals | 2026-12-04 | +17.0 | 2 | – | – | tracking (2/150 forward events) |
| share of stocks printing a red accumulation bar: high third (≥ 0.0292) | more reversals | 2026-12-04 | +14.2 | 2 | – | – | tracking (2/150 forward events) |
| SPY 13-week return: low third (≤ -0.0441) | more reversals | 2026-12-04 | +11.4 | 2 | – | – | tracking (2/150 forward events) |
| VIX: high third (≥ 23.4) | more reversals | 2026-12-04 | +11.3 | 2 | – | – | tracking (2/150 forward events) |
| copper/gold 13-week change: low third (≤ -0.079) | more reversals | 2026-12-04 | +10.5 | 2 | – | – | tracking (2/150 forward events) |
| SPY drawdown from its 52-week high: low third (≤ -0.0822) | more reversals | 2026-12-04 | +10.0 | 2 | – | – | tracking (2/150 forward events) |
| 10-year yield 13-week change: low third (≤ -0.146) | more reversals | 2026-12-04 | +9.1 | 2 | – | – | tracking (2/150 forward events) |
| VIX 52-week percentile: high third (≥ 0.865) | more reversals | 2026-12-04 | +8.4 | 2 | – | – | tracking (2/150 forward events) |
| group stage-2 breadth: high third (≥ 0.4) | fewer reversals | 2026-12-04 | -8.4 | 2 | +0.0 | – | tracking (2/150 forward events) |
| 10y - 3m curve: high third (≥ 1.37) | fewer reversals | 2026-12-04 | -8.2 | 2 | – | – | tracking (2/150 forward events) |
| credit (HYG/IEF) 13-week change: low third (≤ -0.0167) | more reversals | 2026-12-04 | +8.1 | 2 | – | – | tracking (2/150 forward events) |
| SPY above its 40-week average | fewer reversals | 2026-12-04 | -8.0 | 2 | – | – | tracking (2/150 forward events) |
| group accumulation breadth: high third (≥ 0.25) | more reversals | 2026-12-04 | +7.4 | 2 | +0.0 | – | tracking (2/150 forward events) |
| share of stocks above 40w avg: high third (≥ 0.585) | fewer reversals | 2026-12-04 | -7.3 | 2 | – | – | tracking (2/150 forward events) |

## Strongest model weights (logistic, per standard deviation)

| feature | kind | weight |
|---|---|---|
| close location in the week's range | chart | +0.416 |
| SPY 13-week return | macro | -0.330 |
| stop distance (ATR) | chart | -0.271 |
| 10-year yield 13-week change | macro | -0.259 |
| SPY above its 40-week average | macro | +0.248 |
| share of stocks above 40w avg | macro | -0.224 |
| copper/gold 13-week change | macro | +0.222 |
| distance to the Trend line (ATR) | chart | -0.219 |
| candle body (weekly ATR) | chart | -0.209 |
| share of stocks printing a red accumulation bar | macro | +0.189 |
| weekly RSI | chart | +0.188 |
| equal weight vs SPY (13w) | macro | -0.170 |

## Live record (predictions logged before their outcomes)

7 of 80 logged predictions resolved: success 0% vs mean predicted 31%; Brier skill vs base rate +0.152; AUC – (shown from 50 resolved); mean R -1.66.

_Selection aid, not advice. Past events use today's S&P 1500 members (survivorship), and the history was already used by earlier IFI tests, so walk-forward numbers are hypothesis-grade. The live record is the test that counts. R007 sets S3 and E are held out of all learning until T2 is done._
