# IFI Lab results: daily · stocks
_Run 2026-11-28 19:43 UTC · 61 symbols · 2000-01-03 to 2026-11-27 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

> **Survivorship bias:** this stock list was chosen in 2026 from today's large caps, so random long entries earn money too. Judge stock setups by their edge over the random-entry control, not by raw expectancy.

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.040R, X2_target2R +0.109R, X3_target3R +0.157R, X4_trendline_trail +0.050R, X5_chandelier3atr +0.140R, X6_partial1R_then_line +0.002R, X7_stage_drop +0.064R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 523 | 0.409 | 2.301 | -1.042 | 0.326 | -1.019 | 0.326 | 0.174 | 0.108 | 0.278 | 0.379 | 0.355 | 0.296 | 0.157 | 0.282 | 26.862 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 525 | 0.432 | 1.683 | -0.777 | 0.286 | -0.264 | 0.272 | 0.140 | 0.053 | 0.210 | 0.371 | 0.380 | 0.191 | 0.140 | 0.305 | 20.074 | REJECT |
| E4_anchor_reclaim | X3_target3R | 3182 | 0.473 | 1.654 | -0.960 | 0.277 | -0.204 | 0.277 | 0.224 | 0.192 | 0.244 | 0.312 | 0.308 | 0.246 | 0.157 | 0.211 | 38.909 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 524 | 0.452 | 1.815 | -1.047 | 0.247 | -1.011 | 0.247 | 0.118 | 0.061 | 0.236 | 0.260 | 0.250 | 0.244 | 0.109 | 0.221 | 21.569 | ADOPT |
| E4_anchor_reclaim | X2_target2R | 3186 | 0.491 | 1.453 | -0.962 | 0.223 | -0.054 | 0.223 | 0.177 | 0.148 | 0.201 | 0.245 | 0.245 | 0.200 | 0.109 | 0.155 | 34.509 | ADOPT |
| E1b_trigger_counter_trend | X3_target3R | 2519 | 0.388 | 2.183 | -1.049 | 0.206 | -1.017 | 0.206 | 0.140 | 0.090 | 0.141 | 0.291 | 0.211 | 0.201 | 0.157 | 0.214 | 25.996 | REJECT |
| E5_score4 | X3_target3R | 5317 | 0.418 | 1.917 | -1.025 | 0.203 | -1.015 | 0.203 | 0.158 | 0.140 | 0.184 | 0.224 | 0.209 | 0.198 | 0.157 | 0.198 | 32.451 | ADOPT |
| E3_stage2_transition | X3_target3R | 2512 | 0.412 | 1.894 | -1.001 | 0.191 | -1.013 | 0.191 | 0.130 | 0.088 | 0.198 | 0.184 | 0.157 | 0.225 | 0.157 | 0.216 | 34.180 | REJECT |
| E5_score4 | X2_target2R | 5621 | 0.451 | 1.609 | -1.023 | 0.165 | -1.009 | 0.165 | 0.130 | 0.113 | 0.146 | 0.186 | 0.171 | 0.159 | 0.109 | 0.143 | 27.840 | ADOPT |
| E3_stage2_transition | X2_target2R | 2544 | 0.445 | 1.621 | -1.005 | 0.164 | -1.008 | 0.164 | 0.108 | 0.077 | 0.171 | 0.156 | 0.140 | 0.187 | 0.109 | 0.159 | 28.824 | ADOPT |
| E1_trigger_with_trend | X1_time10 | 527 | 0.539 | 0.965 | -0.775 | 0.163 | 0.118 | 0.163 | 0.072 | 0.022 | 0.150 | 0.176 | 0.165 | 0.160 | 0.040 | 0.144 | 8.660 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 3923 | 0.366 | 1.366 | -0.552 | 0.151 | -0.255 | 0.148 | 0.108 | 0.083 | 0.128 | 0.175 | 0.166 | 0.136 | 0.064 | 0.108 | 23.594 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 2606 | 0.380 | 1.740 | -0.824 | 0.150 | -0.444 | 0.146 | 0.084 | 0.055 | 0.046 | 0.289 | 0.164 | 0.137 | 0.140 | 0.211 | 19.550 | REJECT |
| E5_score4 | X7_stage_drop | 6421 | 0.353 | 1.585 | -0.647 | 0.142 | -0.305 | 0.132 | 0.103 | 0.076 | 0.132 | 0.152 | 0.134 | 0.150 | 0.064 | 0.098 | 22.574 | ADOPT |
| E3_stage2_transition | X5_chandelier3atr | 2863 | 0.393 | 1.381 | -0.666 | 0.137 | -0.284 | 0.132 | 0.087 | 0.060 | 0.130 | 0.146 | 0.097 | 0.178 | 0.140 | 0.205 | 20.633 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 2525 | 0.425 | 1.739 | -1.050 | 0.134 | -1.012 | 0.134 | 0.076 | 0.046 | 0.070 | 0.218 | 0.149 | 0.120 | 0.109 | 0.160 | 21.015 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 3589 | 0.419 | 1.130 | -0.596 | 0.128 | -0.197 | 0.126 | 0.088 | 0.070 | 0.088 | 0.168 | 0.146 | 0.109 | 0.140 | 0.204 | 21.617 | REJECT |
| E5_score4 | X4_trendline_trail | 6769 | 0.338 | 1.484 | -0.570 | 0.125 | -0.285 | 0.116 | 0.091 | 0.072 | 0.107 | 0.144 | 0.127 | 0.122 | 0.050 | 0.084 | 19.870 | ADOPT |
| E4_anchor_reclaim | X4_trendline_trail | 4297 | 0.336 | 1.283 | -0.474 | 0.115 | -0.252 | 0.113 | 0.078 | 0.058 | 0.087 | 0.144 | 0.124 | 0.106 | 0.050 | 0.093 | 19.729 | ADOPT |
| E5_score4 | X5_chandelier3atr | 6558 | 0.389 | 1.364 | -0.690 | 0.110 | -0.287 | 0.106 | 0.075 | 0.055 | 0.104 | 0.116 | 0.094 | 0.127 | 0.140 | 0.184 | 19.502 | REJECT |
| E3_stage2_transition | X7_stage_drop | 3127 | 0.319 | 1.441 | -0.516 | 0.108 | -0.284 | 0.104 | 0.061 | 0.033 | 0.110 | 0.107 | 0.064 | 0.153 | 0.064 | 0.110 | 18.304 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 1255 | 0.321 | 2.626 | -1.096 | 0.099 | -1.035 | 0.099 | 0.003 | -0.046 | 0.051 | 0.155 | 0.134 | 0.067 | 0.157 | 0.238 | 15.527 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 3132 | 0.287 | 1.285 | -0.387 | 0.093 | -0.223 | 0.088 | 0.049 | 0.027 | 0.081 | 0.107 | 0.065 | 0.121 | 0.050 | 0.098 | 13.762 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 1272 | 0.315 | 2.408 | -0.976 | 0.091 | -1.014 | 0.072 | -0.026 | -0.080 | 0.024 | 0.167 | 0.144 | 0.042 | 0.140 | 0.241 | 15.656 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 4303 | 0.383 | 0.954 | -0.477 | 0.072 | -0.218 | 0.072 | 0.046 | 0.031 | 0.048 | 0.096 | 0.078 | 0.065 | 0.002 | 0.026 | 19.340 | ADOPT |
| E1_trigger_with_trend | X7_stage_drop | 555 | 0.443 | 0.494 | -0.265 | 0.072 | -0.046 | 0.069 | 0.003 | -0.037 | 0.022 | 0.127 | 0.038 | 0.106 | 0.064 | 0.191 | 3.661 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 555 | 0.445 | 0.471 | -0.261 | 0.065 | -0.044 | 0.062 | -0.001 | -0.043 | 0.005 | 0.133 | 0.039 | 0.092 | 0.050 | 0.169 | 3.234 | REJECT |
| E5_score4 | X6_partial1R_then_line | 6860 | 0.412 | 0.976 | -0.576 | 0.063 | -0.212 | 0.063 | 0.039 | 0.025 | 0.048 | 0.081 | 0.066 | 0.061 | 0.002 | 0.021 | 19.057 | ADOPT |
| E3_stage2_transition | X1_time10 | 3012 | 0.508 | 0.717 | -0.646 | 0.046 | 0.012 | 0.046 | 0.015 | -0.009 | 0.044 | 0.048 | 0.034 | 0.057 | 0.040 | 0.083 | 9.124 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 3132 | 0.328 | 0.928 | -0.388 | 0.044 | -0.203 | 0.044 | 0.016 | -0.002 | 0.035 | 0.055 | 0.028 | 0.061 | 0.002 | 0.031 | 13.499 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 3986 | 0.523 | 0.632 | -0.603 | 0.043 | 0.038 | 0.043 | 0.019 | -0.003 | 0.016 | 0.071 | 0.047 | 0.039 | 0.040 | 0.079 | 9.312 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 555 | 0.447 | 0.410 | -0.261 | 0.038 | -0.043 | 0.038 | -0.012 | -0.042 | -0.006 | 0.088 | -0.000 | 0.079 | 0.002 | 0.074 | 3.232 | REJECT |
| E5_score4 | X1_time10 | 7618 | 0.501 | 0.770 | -0.697 | 0.038 | 0.002 | 0.038 | 0.016 | 0.008 | 0.024 | 0.053 | 0.042 | 0.034 | 0.040 | 0.066 | 8.942 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 1260 | 0.378 | 1.906 | -1.100 | 0.036 | -1.029 | 0.036 | -0.048 | -0.097 | -0.007 | 0.085 | 0.041 | 0.031 | 0.109 | 0.177 | 11.550 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 2618 | 0.481 | 0.963 | -0.824 | 0.035 | -0.057 | 0.035 | -0.007 | -0.032 | 0.007 | 0.073 | 0.039 | 0.032 | 0.040 | 0.086 | 8.341 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 2804 | 0.451 | 0.355 | -0.320 | -0.015 | -0.037 | -0.015 | -0.035 | -0.046 | -0.016 | -0.015 | -0.003 | -0.026 | 0.064 | 0.117 | 2.235 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 2804 | 0.453 | 0.350 | -0.320 | -0.016 | -0.036 | -0.016 | -0.035 | -0.048 | -0.019 | -0.013 | -0.005 | -0.026 | 0.050 | 0.101 | 2.148 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 2804 | 0.456 | 0.341 | -0.319 | -0.018 | -0.034 | -0.018 | -0.037 | -0.048 | -0.019 | -0.017 | -0.009 | -0.026 | 0.002 | 0.033 | 2.147 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 1278 | 0.451 | 0.488 | -0.460 | -0.032 | -0.046 | -0.032 | -0.069 | -0.091 | -0.021 | -0.045 | -0.044 | -0.022 | 0.064 | 0.147 | 2.202 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 1278 | 0.451 | 0.474 | -0.460 | -0.039 | -0.046 | -0.039 | -0.074 | -0.098 | -0.034 | -0.045 | -0.047 | -0.032 | 0.050 | 0.124 | 2.095 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 1278 | 0.456 | 0.455 | -0.456 | -0.040 | -0.038 | -0.040 | -0.073 | -0.095 | -0.036 | -0.045 | -0.048 | -0.033 | 0.002 | 0.047 | 2.091 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 1272 | 0.392 | 1.390 | -0.971 | -0.047 | -0.754 | -0.049 | -0.125 | -0.162 | -0.041 | -0.053 | -0.017 | -0.075 | 0.040 | 0.108 | 7.108 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 15,308 | 0.213 | 0.157 | 0.055 |
| X2_target2R | 15,660 | 0.164 | 0.109 | 0.055 |
| X5_chandelier3atr | 17,413 | 0.128 | 0.140 | -0.012 |
| X7_stage_drop | 18,108 | 0.099 | 0.064 | 0.035 |
| X4_trendline_trail | 18,835 | 0.083 | 0.050 | 0.033 |
| X6_partial1R_then_line | 18,932 | 0.042 | 0.002 | 0.040 |
| X1_time10 | 19,033 | 0.038 | 0.040 | -0.003 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.021 | -0.100 | 0.212 | 175,132 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.040 | -0.191 | 0.211 | 287,979 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.073 | -0.349 | 0.208 | 653,634 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.005 | 0.020 | -0.080 | 0.251 | 170,751 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.010 | 0.038 | -0.157 | 0.245 | 274,684 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.020 | 0.070 | -0.298 | 0.234 | 608,166 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.031 | -0.132 | 0.232 | 225,326 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.059 | -0.257 | 0.231 | 469,553 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.110 | -0.474 | 0.232 | 1,648,222 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 236 | 0.063 | 319 | 0.066 | -0.003 | -0.188 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 225 | 0.072 | 300 | 0.447 | -0.375 | -0.823 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 747 | 0.004 | 2057 | -0.023 | 0.027 | -0.030 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 695 | 0.204 | 1911 | 0.130 | 0.074 | -0.147 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 314 | -0.086 | 964 | -0.024 | -0.063 | -0.178 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 311 | -0.005 | 961 | 0.122 | -0.127 | -0.493 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 1869 | 0.091 | 1263 | 0.097 | -0.006 | -0.147 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 1709 | 0.157 | 1154 | 0.108 | 0.048 | -0.086 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 2608 | 0.126 | 1689 | 0.099 | 0.027 | -0.071 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 2221 | 0.136 | 1368 | 0.114 | 0.022 | -0.088 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 4452 | 0.143 | 2317 | 0.091 | 0.052 | -0.049 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 4412 | 0.125 | 2146 | 0.079 | 0.046 | -0.058 | NO CLEAR EFFECT |

## P3 · Earnings drift (stocks)

| test | n | mean | mean_vs_spy | hit_vs_spy | ci_low |
|---|---|---|---|---|---|
| Positive earnings gap → hold 20 bars | 755 | 0.016 | 0.010 | 0.532 |  |
| IFI setups ≤20 bars after positive gap (R, X4) | 807 | 0.165 |  |  | 0.081 |
| Same setups at other times (R, X4) | 18028 | 0.080 |  |  | 0.063 |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.031 | -0.146 | 0.215 | 229,039 |
| Max 1 open per sector | 0.034 | -0.127 | 0.269 | 245,304 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 1278 | 47.544 | 0.282 | 0.462 | 14 | 0.043 | -0.078 | 0.555 | 313,289 |
| 0.75% | 1278 | 47.544 | 0.282 | 0.462 | 14 | 0.065 | -0.115 | 0.562 | 538,551 |
| 1.00% | 1278 | 47.544 | 0.282 | 0.462 | 14 | 0.086 | -0.151 | 0.568 | 908,785 |

## E6 · Playbook E4 after a positive earnings gap (stocks)

| group | n | expectancy | ci_low | verdict |
|---|---|---|---|---|
| E4 ≤20 bars after positive gap | 201 | 0.426 |  |  |
| E4 at other times | 2981 | 0.267 |  |  |
| Difference (95% CI low) | 3182 | 0.159 | -0.015 | NO CLEAR EFFECT |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.