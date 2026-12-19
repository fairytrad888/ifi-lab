# IFI Lab results: daily · stocks
_Run 2026-12-19 16:43 UTC · 61 symbols · 2000-01-03 to 2026-12-18 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

> **Survivorship bias:** this stock list was chosen in 2026 from today's large caps, so random long entries earn money too. Judge stock setups by their edge over the random-entry control, not by raw expectancy.

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.035R, X2_target2R +0.105R, X3_target3R +0.160R, X4_trendline_trail +0.055R, X5_chandelier3atr +0.136R, X6_partial1R_then_line +0.008R, X7_stage_drop +0.073R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 524 | 0.408 | 2.301 | -1.042 | 0.323 | -1.019 | 0.323 | 0.176 | 0.096 | 0.278 | 0.373 | 0.355 | 0.291 | 0.160 | 0.280 | 26.817 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 526 | 0.432 | 1.683 | -0.778 | 0.284 | -0.265 | 0.269 | 0.141 | 0.032 | 0.210 | 0.366 | 0.380 | 0.186 | 0.136 | 0.287 | 20.042 | REJECT |
| E4_anchor_reclaim | X3_target3R | 3184 | 0.472 | 1.652 | -0.959 | 0.274 | -0.205 | 0.274 | 0.223 | 0.194 | 0.244 | 0.306 | 0.304 | 0.244 | 0.160 | 0.210 | 38.963 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 525 | 0.451 | 1.815 | -1.047 | 0.245 | -1.012 | 0.245 | 0.120 | 0.064 | 0.236 | 0.255 | 0.250 | 0.239 | 0.105 | 0.215 | 21.533 | ADOPT |
| E4_anchor_reclaim | X2_target2R | 3188 | 0.490 | 1.453 | -0.962 | 0.221 | -0.058 | 0.221 | 0.175 | 0.141 | 0.201 | 0.241 | 0.244 | 0.198 | 0.105 | 0.151 | 34.552 | ADOPT |
| E1b_trigger_counter_trend | X3_target3R | 2525 | 0.389 | 2.182 | -1.049 | 0.206 | -1.017 | 0.206 | 0.139 | 0.091 | 0.141 | 0.291 | 0.211 | 0.201 | 0.160 | 0.217 | 25.987 | REJECT |
| E5_score4 | X3_target3R | 5325 | 0.417 | 1.914 | -1.025 | 0.202 | -1.015 | 0.202 | 0.157 | 0.122 | 0.184 | 0.222 | 0.208 | 0.197 | 0.160 | 0.200 | 32.458 | ADOPT |
| E3_stage2_transition | X3_target3R | 2521 | 0.413 | 1.884 | -1.002 | 0.191 | -1.013 | 0.191 | 0.128 | 0.098 | 0.198 | 0.184 | 0.158 | 0.224 | 0.160 | 0.214 | 34.111 | REJECT |
| E5_score4 | X2_target2R | 5629 | 0.451 | 1.607 | -1.023 | 0.164 | -1.009 | 0.164 | 0.129 | 0.104 | 0.146 | 0.183 | 0.171 | 0.157 | 0.105 | 0.137 | 27.849 | ADOPT |
| E3_stage2_transition | X2_target2R | 2553 | 0.446 | 1.613 | -1.005 | 0.163 | -1.008 | 0.163 | 0.110 | 0.087 | 0.171 | 0.155 | 0.141 | 0.185 | 0.105 | 0.152 | 28.774 | ADOPT |
| E1_trigger_with_trend | X1_time10 | 528 | 0.538 | 0.965 | -0.776 | 0.160 | 0.114 | 0.160 | 0.066 | 0.023 | 0.150 | 0.171 | 0.165 | 0.156 | 0.035 | 0.133 | 8.650 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 3927 | 0.366 | 1.365 | -0.552 | 0.149 | -0.256 | 0.147 | 0.107 | 0.080 | 0.128 | 0.171 | 0.164 | 0.134 | 0.073 | 0.117 | 23.598 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 2612 | 0.380 | 1.734 | -0.825 | 0.148 | -0.446 | 0.144 | 0.083 | 0.047 | 0.046 | 0.283 | 0.162 | 0.134 | 0.136 | 0.203 | 19.560 | REJECT |
| E5_score4 | X7_stage_drop | 6430 | 0.353 | 1.582 | -0.646 | 0.140 | -0.305 | 0.131 | 0.100 | 0.079 | 0.132 | 0.149 | 0.133 | 0.148 | 0.073 | 0.108 | 22.576 | ADOPT |
| E3_stage2_transition | X5_chandelier3atr | 2873 | 0.393 | 1.376 | -0.666 | 0.137 | -0.281 | 0.131 | 0.088 | 0.055 | 0.130 | 0.144 | 0.098 | 0.175 | 0.136 | 0.195 | 20.597 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 2531 | 0.425 | 1.736 | -1.051 | 0.134 | -1.012 | 0.134 | 0.077 | 0.048 | 0.070 | 0.218 | 0.151 | 0.119 | 0.105 | 0.156 | 21.009 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 3592 | 0.419 | 1.129 | -0.597 | 0.127 | -0.197 | 0.125 | 0.088 | 0.062 | 0.088 | 0.166 | 0.145 | 0.108 | 0.136 | 0.194 | 21.616 | REJECT |
| E5_score4 | X4_trendline_trail | 6778 | 0.338 | 1.481 | -0.569 | 0.124 | -0.285 | 0.115 | 0.088 | 0.067 | 0.107 | 0.141 | 0.127 | 0.121 | 0.055 | 0.088 | 19.871 | ADOPT |
| E4_anchor_reclaim | X4_trendline_trail | 4301 | 0.335 | 1.280 | -0.474 | 0.114 | -0.252 | 0.112 | 0.077 | 0.059 | 0.087 | 0.141 | 0.123 | 0.105 | 0.055 | 0.096 | 19.734 | ADOPT |
| E5_score4 | X5_chandelier3atr | 6566 | 0.389 | 1.363 | -0.690 | 0.110 | -0.287 | 0.106 | 0.075 | 0.056 | 0.104 | 0.116 | 0.094 | 0.126 | 0.136 | 0.177 | 19.498 | REJECT |
| E3_stage2_transition | X7_stage_drop | 3139 | 0.318 | 1.438 | -0.515 | 0.107 | -0.284 | 0.102 | 0.059 | 0.037 | 0.110 | 0.104 | 0.064 | 0.150 | 0.073 | 0.123 | 18.266 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 1262 | 0.323 | 2.604 | -1.095 | 0.098 | -1.035 | 0.098 | -0.004 | -0.078 | 0.051 | 0.150 | 0.133 | 0.064 | 0.160 | 0.238 | 15.512 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 3144 | 0.287 | 1.282 | -0.387 | 0.092 | -0.223 | 0.087 | 0.049 | 0.020 | 0.081 | 0.104 | 0.065 | 0.119 | 0.055 | 0.104 | 13.737 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 1279 | 0.315 | 2.393 | -0.975 | 0.086 | -1.014 | 0.068 | -0.029 | -0.082 | 0.024 | 0.157 | 0.140 | 0.036 | 0.136 | 0.233 | 15.649 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 4307 | 0.383 | 0.953 | -0.477 | 0.071 | -0.218 | 0.071 | 0.046 | 0.032 | 0.048 | 0.094 | 0.078 | 0.064 | 0.008 | 0.034 | 19.345 | ADOPT |
| E1_trigger_with_trend | X7_stage_drop | 556 | 0.442 | 0.487 | -0.266 | 0.067 | -0.047 | 0.065 | 0.004 | -0.034 | 0.022 | 0.118 | 0.038 | 0.098 | 0.073 | 0.199 | 3.678 | REJECT |
| E5_score4 | X6_partial1R_then_line | 6869 | 0.412 | 0.975 | -0.575 | 0.063 | -0.212 | 0.063 | 0.039 | 0.026 | 0.048 | 0.079 | 0.066 | 0.060 | 0.008 | 0.028 | 19.059 | ADOPT |
| E1_trigger_with_trend | X4_trendline_trail | 556 | 0.444 | 0.465 | -0.262 | 0.061 | -0.045 | 0.058 | -0.002 | -0.034 | 0.005 | 0.124 | 0.039 | 0.084 | 0.055 | 0.177 | 3.237 | REJECT |
| E3_stage2_transition | X1_time10 | 3023 | 0.507 | 0.717 | -0.645 | 0.045 | 0.009 | 0.045 | 0.011 | -0.009 | 0.044 | 0.045 | 0.035 | 0.055 | 0.035 | 0.077 | 9.122 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 3144 | 0.328 | 0.926 | -0.387 | 0.043 | -0.203 | 0.043 | 0.014 | -0.001 | 0.035 | 0.053 | 0.027 | 0.059 | 0.008 | 0.038 | 13.476 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 3990 | 0.523 | 0.632 | -0.603 | 0.042 | 0.038 | 0.042 | 0.018 | 0.005 | 0.016 | 0.069 | 0.047 | 0.038 | 0.035 | 0.072 | 9.310 | REJECT |
| E5_score4 | X1_time10 | 7626 | 0.501 | 0.771 | -0.697 | 0.038 | 0.001 | 0.038 | 0.016 | 0.003 | 0.024 | 0.053 | 0.042 | 0.033 | 0.035 | 0.062 | 8.942 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 556 | 0.446 | 0.406 | -0.262 | 0.036 | -0.044 | 0.036 | -0.011 | -0.035 | -0.006 | 0.083 | -0.000 | 0.073 | 0.008 | 0.079 | 3.236 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 2625 | 0.480 | 0.965 | -0.824 | 0.036 | -0.057 | 0.036 | -0.009 | -0.032 | 0.007 | 0.074 | 0.040 | 0.032 | 0.035 | 0.079 | 8.352 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 1267 | 0.379 | 1.894 | -1.099 | 0.035 | -1.028 | 0.035 | -0.049 | -0.097 | -0.007 | 0.082 | 0.042 | 0.028 | 0.105 | 0.178 | 11.552 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 2811 | 0.452 | 0.354 | -0.320 | -0.015 | -0.037 | -0.015 | -0.034 | -0.044 | -0.016 | -0.014 | -0.003 | -0.026 | 0.073 | 0.124 | 2.234 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 2811 | 0.454 | 0.349 | -0.319 | -0.016 | -0.035 | -0.016 | -0.034 | -0.044 | -0.019 | -0.012 | -0.005 | -0.026 | 0.055 | 0.106 | 2.147 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 2811 | 0.457 | 0.340 | -0.319 | -0.018 | -0.032 | -0.018 | -0.035 | -0.044 | -0.019 | -0.016 | -0.009 | -0.026 | 0.008 | 0.039 | 2.147 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 1285 | 0.454 | 0.486 | -0.461 | -0.032 | -0.041 | -0.032 | -0.071 | -0.088 | -0.021 | -0.043 | -0.041 | -0.023 | 0.073 | 0.157 | 2.202 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 1285 | 0.453 | 0.472 | -0.461 | -0.038 | -0.041 | -0.038 | -0.075 | -0.096 | -0.034 | -0.043 | -0.044 | -0.033 | 0.055 | 0.135 | 2.096 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 1285 | 0.458 | 0.454 | -0.457 | -0.039 | -0.037 | -0.039 | -0.073 | -0.093 | -0.036 | -0.043 | -0.045 | -0.034 | 0.008 | 0.056 | 2.092 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 1279 | 0.392 | 1.382 | -0.970 | -0.047 | -0.741 | -0.049 | -0.122 | -0.163 | -0.041 | -0.053 | -0.013 | -0.079 | 0.035 | 0.099 | 7.109 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 15,341 | 0.212 | 0.160 | 0.051 |
| X2_target2R | 15,693 | 0.163 | 0.105 | 0.058 |
| X5_chandelier3atr | 17,448 | 0.127 | 0.136 | -0.009 |
| X7_stage_drop | 18,148 | 0.098 | 0.073 | 0.025 |
| X4_trendline_trail | 18,875 | 0.082 | 0.055 | 0.027 |
| X6_partial1R_then_line | 18,972 | 0.042 | 0.008 | 0.034 |
| X1_time10 | 19,071 | 0.037 | 0.035 | 0.003 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.021 | -0.100 | 0.206 | 172,737 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.039 | -0.191 | 0.206 | 280,885 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.071 | -0.349 | 0.203 | 627,666 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.005 | 0.019 | -0.080 | 0.235 | 165,039 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.010 | 0.036 | -0.157 | 0.228 | 257,312 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.020 | 0.065 | -0.298 | 0.217 | 538,795 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.032 | -0.128 | 0.248 | 232,188 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.061 | -0.241 | 0.255 | 498,532 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.115 | -0.432 | 0.265 | 1,857,771 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 236 | 0.056 | 320 | 0.064 | -0.008 | -0.206 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 225 | 0.072 | 301 | 0.442 | -0.369 | -0.781 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 747 | 0.004 | 2064 | -0.023 | 0.027 | -0.031 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 695 | 0.201 | 1917 | 0.128 | 0.073 | -0.160 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 314 | -0.086 | 971 | -0.023 | -0.064 | -0.182 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 311 | -0.011 | 968 | 0.118 | -0.129 | -0.527 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 1875 | 0.089 | 1269 | 0.096 | -0.007 | -0.133 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 1714 | 0.156 | 1159 | 0.108 | 0.048 | -0.103 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 2610 | 0.125 | 1691 | 0.098 | 0.027 | -0.083 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 2222 | 0.136 | 1370 | 0.112 | 0.023 | -0.092 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 4456 | 0.142 | 2322 | 0.089 | 0.052 | -0.048 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 4416 | 0.124 | 2150 | 0.080 | 0.044 | -0.077 | NO CLEAR EFFECT |

## P3 · Earnings drift (stocks)

| test | n | mean | mean_vs_spy | hit_vs_spy | ci_low |
|---|---|---|---|---|---|
| Positive earnings gap → hold 20 bars | 758 | 0.016 | 0.009 | 0.532 |  |
| IFI setups ≤20 bars after positive gap (R, X4) | 808 | 0.165 |  |  | 0.082 |
| Same setups at other times (R, X4) | 18067 | 0.079 |  |  | 0.061 |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.030 | -0.146 | 0.208 | 223,219 |
| Max 1 open per sector | 0.034 | -0.127 | 0.265 | 242,816 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 1276 | 47.369 | 0.257 | 0.455 | 14 | 0.042 | -0.075 | 0.552 | 300,350 |
| 0.75% | 1276 | 47.369 | 0.257 | 0.455 | 14 | 0.062 | -0.112 | 0.556 | 505,301 |
| 1.00% | 1276 | 47.369 | 0.257 | 0.455 | 14 | 0.082 | -0.146 | 0.559 | 834,239 |

## E6 · Playbook E4 after a positive earnings gap (stocks)

| group | n | expectancy | ci_low | verdict |
|---|---|---|---|---|
| E4 ≤20 bars after positive gap | 201 | 0.422 |  |  |
| E4 at other times | 2983 | 0.264 |  |  |
| Difference (95% CI low) | 3184 | 0.157 | -0.012 | NO CLEAR EFFECT |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.