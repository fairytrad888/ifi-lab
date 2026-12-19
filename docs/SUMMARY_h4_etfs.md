# IFI Lab results: h4 · etfs
_Run 2026-12-19 16:43 UTC · 16 symbols · 2023-11-10 to 2026-12-18 · split 2025-05-30 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 -0.046R, X2_target2R -0.006R, X3_target3R +0.019R, X4_trendline_trail -0.060R, X5_chandelier3atr -0.031R, X6_partial1R_then_line -0.071R, X7_stage_drop -0.046R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 165 | 0.442 | 2.102 | -0.882 | 0.438 | -0.279 | 0.430 | 0.123 | -0.021 | 0.487 | 0.390 | 0.217 | 0.636 | -0.031 | 0.249 | 18.752 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X3_target3R | 161 | 0.447 | 2.310 | -1.135 | 0.406 | -1.031 | 0.406 | 0.126 | 0.004 | 0.574 | 0.248 | 0.290 | 0.509 | 0.019 | 0.262 | 22.919 | ADOPT |
| E1_trigger_with_trend | X3_target3R | 41 | 0.439 | 2.083 | -1.098 | 0.298 | -1.028 | 0.298 | -0.217 | -0.512 | 0.452 | 0.179 | 0.267 | 0.331 | 0.019 | 0.495 | 23.439 | INCONCLUSIVE (too few trades) |
| E2_exhaustion_confluence | X1_time10 | 87 | 0.425 | 2.050 | -1.063 | 0.261 | -1.024 | 0.261 | -0.122 | -0.455 | 0.223 | 0.289 | 0.611 | 0.057 | -0.046 | 0.214 | 6.540 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X2_target2R | 42 | 0.500 | 1.624 | -1.140 | 0.242 | -0.507 | 0.242 | -0.195 | -0.431 | 0.483 | 0.042 | 0.204 | 0.279 | -0.006 | 0.393 | 18.310 | INCONCLUSIVE (too few trades) |
| E2_exhaustion_confluence | X5_chandelier3atr | 87 | 0.356 | 2.498 | -1.023 | 0.232 | -0.977 | 0.216 | -0.216 | -0.417 | 0.285 | 0.192 | 0.458 | 0.100 | -0.031 | 0.319 | 12.862 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 167 | 0.551 | 1.158 | -0.926 | 0.222 | 0.142 | 0.222 | 0.010 | -0.104 | 0.382 | 0.063 | 0.104 | 0.330 | -0.046 | 0.131 | 8.048 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X1_time10 | 42 | 0.595 | 1.050 | -1.037 | 0.205 | 0.467 | 0.205 | -0.138 | -0.314 | 0.488 | -0.029 | 0.278 | 0.132 | -0.046 | 0.308 | 8.310 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X3_target3R | 198 | 0.460 | 1.571 | -0.959 | 0.204 | -0.199 | 0.204 | 0.005 | -0.088 | 0.196 | 0.211 | 0.238 | 0.174 | 0.019 | 0.231 | 41.076 | REJECT |
| E1_trigger_with_trend | X5_chandelier3atr | 42 | 0.524 | 1.258 | -0.972 | 0.196 | 0.190 | 0.196 | -0.197 | -0.413 | 0.442 | -0.008 | 0.135 | 0.256 | -0.031 | 0.497 | 17.095 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X2_target2R | 199 | 0.472 | 1.429 | -0.953 | 0.172 | -0.137 | 0.172 | -0.005 | -0.113 | 0.160 | 0.183 | 0.175 | 0.170 | -0.006 | 0.162 | 36.894 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X2_target2R | 161 | 0.453 | 1.691 | -1.135 | 0.146 | -1.031 | 0.146 | -0.072 | -0.202 | 0.284 | 0.017 | 0.036 | 0.245 | -0.006 | 0.188 | 17.894 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 45 | 0.622 | 0.389 | -0.307 | 0.126 | 0.142 | 0.126 | -0.009 | -0.090 | 0.203 | 0.059 | 0.116 | 0.137 | -0.071 | 0.179 | 3.800 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X4_trendline_trail | 45 | 0.600 | 0.396 | -0.326 | 0.107 | 0.123 | 0.107 | -0.038 | -0.122 | 0.176 | 0.047 | 0.118 | 0.095 | -0.060 | 0.277 | 3.822 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X7_stage_drop | 45 | 0.600 | 0.389 | -0.326 | 0.103 | 0.123 | 0.103 | -0.041 | -0.123 | 0.176 | 0.039 | 0.118 | 0.087 | -0.046 | 0.325 | 3.844 | INCONCLUSIVE (too few trades) |
| E2_exhaustion_confluence | X3_target3R | 86 | 0.349 | 2.442 | -1.161 | 0.096 | -1.059 | 0.096 | -0.269 | -0.457 | 0.015 | 0.157 | 0.278 | -0.012 | 0.019 | 0.351 | 12.523 | REJECT |
| E3_stage2_transition | X3_target3R | 161 | 0.398 | 1.705 | -0.978 | 0.089 | -1.019 | 0.089 | -0.141 | -0.290 | 0.183 | -0.002 | 0.148 | 0.025 | 0.019 | 0.262 | 32.925 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 252 | 0.381 | 0.985 | -0.482 | 0.077 | -0.199 | 0.077 | -0.050 | -0.139 | 0.088 | 0.066 | 0.140 | 0.023 | -0.060 | 0.092 | 20.425 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 239 | 0.364 | 1.100 | -0.512 | 0.075 | -0.171 | 0.075 | -0.065 | -0.133 | 0.128 | 0.026 | 0.109 | 0.047 | -0.046 | 0.118 | 23.314 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 252 | 0.425 | 0.839 | -0.495 | 0.072 | -0.128 | 0.072 | -0.033 | -0.088 | 0.098 | 0.046 | 0.107 | 0.042 | -0.071 | 0.027 | 20.246 | PROMISING (not significant after correction) |
| E5_score4 | X2_target2R | 336 | 0.432 | 1.512 | -1.031 | 0.066 | -1.017 | 0.066 | -0.080 | -0.152 | 0.073 | 0.061 | 0.142 | -0.009 | -0.006 | 0.130 | 27.753 | REJECT |
| E3_stage2_transition | X7_stage_drop | 190 | 0.326 | 1.293 | -0.536 | 0.061 | -0.267 | 0.054 | -0.108 | -0.215 | 0.124 | -0.001 | 0.119 | 0.003 | -0.046 | 0.137 | 19.632 | REJECT |
| E3_stage2_transition | X2_target2R | 163 | 0.417 | 1.493 | -0.980 | 0.051 | -1.016 | 0.051 | -0.139 | -0.232 | 0.146 | -0.040 | 0.100 | -0.000 | -0.006 | 0.196 | 29.466 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 190 | 0.305 | 1.108 | -0.417 | 0.049 | -0.208 | 0.042 | -0.106 | -0.180 | 0.143 | -0.043 | 0.183 | -0.085 | -0.060 | 0.110 | 15.042 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 232 | 0.414 | 0.884 | -0.546 | 0.046 | -0.149 | 0.046 | -0.073 | -0.143 | 0.115 | -0.017 | 0.076 | 0.021 | -0.031 | 0.197 | 18.440 | REJECT |
| E4_anchor_reclaim | X1_time10 | 241 | 0.564 | 0.563 | -0.653 | 0.033 | 0.139 | 0.033 | -0.062 | -0.111 | 0.036 | 0.031 | 0.010 | 0.052 | -0.046 | 0.110 | 9.203 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 190 | 0.332 | 0.887 | -0.423 | 0.011 | -0.205 | 0.011 | -0.103 | -0.167 | 0.093 | -0.068 | 0.084 | -0.061 | -0.071 | 0.043 | 14.953 | REJECT |
| E5_score4 | X7_stage_drop | 389 | 0.319 | 1.348 | -0.642 | -0.008 | -0.343 | -0.008 | -0.125 | -0.192 | 0.094 | -0.081 | 0.019 | -0.032 | -0.046 | 0.073 | 21.607 | REJECT |
| E5_score4 | X4_trendline_trail | 400 | 0.320 | 1.228 | -0.594 | -0.011 | -0.334 | -0.011 | -0.124 | -0.186 | 0.064 | -0.065 | 0.040 | -0.056 | -0.060 | 0.061 | 19.230 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 181 | 0.381 | 1.051 | -0.667 | -0.012 | -0.241 | -0.012 | -0.165 | -0.247 | 0.067 | -0.085 | 0.043 | -0.068 | -0.031 | 0.229 | 17.829 | REJECT |
| E5_score4 | X6_partial1R_then_line | 406 | 0.416 | 0.826 | -0.610 | -0.012 | -0.251 | -0.012 | -0.096 | -0.144 | 0.071 | -0.072 | 0.043 | -0.061 | -0.071 | 0.010 | 18.241 | REJECT |
| E5_score4 | X3_target3R | 326 | 0.374 | 1.646 | -1.027 | -0.027 | -1.027 | -0.027 | -0.183 | -0.264 | 0.011 | -0.056 | 0.036 | -0.089 | 0.019 | 0.173 | 31.853 | REJECT |
| E3_stage2_transition | X1_time10 | 183 | 0.519 | 0.562 | -0.686 | -0.038 | 0.042 | -0.038 | -0.155 | -0.210 | -0.004 | -0.071 | 0.001 | -0.078 | -0.046 | 0.131 | 8.803 | REJECT |
| E5_score4 | X1_time10 | 452 | 0.515 | 0.625 | -0.770 | -0.051 | 0.022 | -0.051 | -0.125 | -0.165 | 0.032 | -0.109 | 0.035 | -0.129 | -0.046 | 0.069 | 8.730 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 86 | 0.372 | 1.787 | -1.160 | -0.064 | -1.056 | -0.064 | -0.371 | -0.533 | -0.183 | 0.026 | 0.102 | -0.162 | -0.006 | 0.265 | 9.605 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 87 | 0.425 | 0.482 | -0.511 | -0.089 | -0.071 | -0.089 | -0.231 | -0.330 | -0.043 | -0.123 | -0.047 | -0.113 | -0.060 | 0.207 | 2.425 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 87 | 0.425 | 0.476 | -0.511 | -0.092 | -0.071 | -0.092 | -0.231 | -0.332 | -0.050 | -0.122 | -0.050 | -0.116 | -0.071 | 0.105 | 2.425 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 178 | 0.461 | 0.270 | -0.401 | -0.092 | -0.037 | -0.092 | -0.171 | -0.227 | -0.103 | -0.082 | -0.152 | -0.039 | -0.071 | 0.056 | 2.056 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 178 | 0.461 | 0.263 | -0.401 | -0.095 | -0.037 | -0.095 | -0.174 | -0.232 | -0.105 | -0.085 | -0.158 | -0.039 | -0.060 | 0.113 | 2.056 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 178 | 0.461 | 0.262 | -0.401 | -0.096 | -0.037 | -0.096 | -0.175 | -0.232 | -0.107 | -0.085 | -0.160 | -0.039 | -0.046 | 0.131 | 2.073 | REJECT |
| E5_score4 | X5_chandelier3atr | 416 | 0.332 | 1.041 | -0.666 | -0.100 | -0.352 | -0.100 | -0.200 | -0.249 | 0.022 | -0.186 | -0.061 | -0.134 | -0.031 | 0.125 | 16.327 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 87 | 0.425 | 0.460 | -0.519 | -0.102 | -0.071 | -0.102 | -0.243 | -0.334 | -0.065 | -0.130 | -0.047 | -0.135 | -0.046 | 0.225 | 2.471 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 973 | 0.135 | 0.019 | 0.116 |
| X2_target2R | 987 | 0.094 | -0.006 | 0.101 |
| X5_chandelier3atr | 1,123 | 0.060 | -0.031 | 0.091 |
| X1_time10 | 1,172 | 0.040 | -0.046 | 0.086 |
| X7_stage_drop | 1,128 | 0.005 | -0.046 | 0.050 |
| X4_trendline_trail | 1,152 | 0.004 | -0.060 | 0.064 |
| X6_partial1R_then_line | 1,158 | -0.003 | -0.071 | 0.068 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.005 | 0.064 | -0.106 | 0.602 | 119,769 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.010 | 0.123 | -0.203 | 0.605 | 140,084 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.020 | 0.223 | -0.371 | 0.600 | 179,604 |
| E1b_trigger_counter_trend | X3_target3R | 0.005 | 0.064 | -0.114 | 0.567 | 119,956 |
| E1b_trigger_counter_trend | X3_target3R | 0.010 | 0.122 | -0.217 | 0.561 | 139,830 |
| E1b_trigger_counter_trend | X3_target3R | 0.020 | 0.213 | -0.397 | 0.536 | 175,329 |
| E2_exhaustion_confluence | X1_time10 | 0.005 | 0.033 | -0.063 | 0.519 | 109,900 |
| E2_exhaustion_confluence | X1_time10 | 0.010 | 0.062 | -0.122 | 0.509 | 119,495 |
| E2_exhaustion_confluence | X1_time10 | 0.020 | 0.113 | -0.233 | 0.484 | 137,072 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 18 | 0.196 | 27 | 0.048 | 0.148 | -0.303 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 15 | 0.355 | 27 | 0.107 | 0.248 | -0.941 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 41 | -0.246 | 137 | -0.049 | -0.197 | -0.594 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 35 | 0.540 | 130 | 0.411 | 0.129 | -1.133 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.287 | 58 | 0.010 | -0.298 | -0.659 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.234 | 58 | 0.464 | -0.698 | -2.057 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 118 | -0.033 | 72 | 0.183 | -0.217 | -0.927 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 112 | -0.063 | 69 | 0.071 | -0.134 | -0.675 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 173 | -0.023 | 79 | 0.294 | -0.317 | -0.840 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 158 | -0.052 | 74 | 0.254 | -0.305 | -0.716 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 287 | -0.125 | 113 | 0.281 | -0.406 | -0.890 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 302 | -0.147 | 114 | 0.027 | -0.174 | -0.560 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1b_trigger_counter_trend + X5_chandelier3atr)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.093 | -0.156 | 0.595 | 129,424 |
| Max 1 open per sector | 0.093 | -0.156 | 0.595 | 129,424 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 219 | 75.605 | 0.240 | 0.461 | 13 | 0.064 | -0.075 | 0.854 | 119,818 |
| 0.75% | 219 | 75.605 | 0.240 | 0.461 | 13 | 0.096 | -0.111 | 0.859 | 130,302 |
| 1.00% | 219 | 75.605 | 0.240 | 0.461 | 13 | 0.126 | -0.146 | 0.863 | 141,113 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.