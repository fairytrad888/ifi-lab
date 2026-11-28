# IFI Lab results: h4 · etfs
_Run 2026-11-28 19:43 UTC · 16 symbols · 2023-11-10 to 2026-11-27 · split 2025-05-19 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 -0.033R, X2_target2R +0.005R, X3_target3R +0.037R, X4_trendline_trail -0.017R, X5_chandelier3atr -0.016R, X6_partial1R_then_line -0.050R, X7_stage_drop -0.012R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 161 | 0.429 | 2.193 | -0.882 | 0.436 | -0.352 | 0.428 | 0.119 | -0.061 | 0.487 | 0.383 | 0.208 | 0.644 | -0.016 | 0.233 | 18.901 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X3_target3R | 158 | 0.430 | 2.447 | -1.116 | 0.417 | -1.032 | 0.417 | 0.128 | -0.063 | 0.574 | 0.264 | 0.278 | 0.542 | 0.037 | 0.267 | 22.380 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X3_target3R | 40 | 0.425 | 2.190 | -1.098 | 0.299 | -1.031 | 0.299 | -0.234 | -0.501 | 0.452 | 0.174 | 0.267 | 0.334 | 0.037 | 0.501 | 23.975 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X2_target2R | 41 | 0.488 | 1.692 | -1.140 | 0.241 | -1.016 | 0.241 | -0.199 | -0.489 | 0.483 | 0.032 | 0.205 | 0.279 | 0.005 | 0.394 | 18.707 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X3_target3R | 192 | 0.474 | 1.565 | -0.961 | 0.237 | -0.154 | 0.237 | 0.034 | -0.127 | 0.196 | 0.275 | 0.275 | 0.204 | 0.037 | 0.249 | 41.734 | REJECT |
| E4_anchor_reclaim | X2_target2R | 193 | 0.487 | 1.437 | -0.955 | 0.210 | -0.112 | 0.210 | 0.027 | -0.073 | 0.160 | 0.259 | 0.227 | 0.196 | 0.005 | 0.179 | 37.218 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X1_time10 | 41 | 0.585 | 1.082 | -1.037 | 0.203 | 0.561 | 0.203 | -0.156 | -0.334 | 0.488 | -0.042 | 0.278 | 0.125 | -0.033 | 0.349 | 8.463 | INCONCLUSIVE (too few trades) |
| E1b_trigger_counter_trend | X1_time10 | 163 | 0.528 | 1.197 | -0.910 | 0.202 | 0.101 | 0.202 | -0.012 | -0.108 | 0.382 | 0.015 | 0.073 | 0.323 | -0.033 | 0.159 | 8.025 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X5_chandelier3atr | 41 | 0.512 | 1.305 | -0.972 | 0.194 | 0.103 | 0.194 | -0.200 | -0.441 | 0.442 | -0.021 | 0.135 | 0.255 | -0.016 | 0.505 | 17.463 | INCONCLUSIVE (too few trades) |
| E1b_trigger_counter_trend | X2_target2R | 158 | 0.430 | 1.780 | -1.116 | 0.130 | -1.032 | 0.130 | -0.100 | -0.246 | 0.284 | -0.019 | 0.014 | 0.235 | 0.005 | 0.191 | 17.361 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 80 | 0.388 | 1.993 | -1.062 | 0.122 | -1.044 | 0.122 | -0.282 | -0.510 | 0.223 | 0.035 | 0.532 | -0.124 | -0.033 | 0.220 | 6.638 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 44 | 0.614 | 0.391 | -0.307 | 0.122 | 0.132 | 0.122 | -0.009 | -0.089 | 0.203 | 0.047 | 0.116 | 0.128 | -0.050 | 0.195 | 3.841 | INCONCLUSIVE (too few trades) |
| E3_stage2_transition | X3_target3R | 156 | 0.410 | 1.723 | -0.994 | 0.120 | -1.019 | 0.120 | -0.109 | -0.230 | 0.183 | 0.056 | 0.196 | 0.043 | 0.037 | 0.267 | 33.756 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 80 | 0.325 | 2.474 | -1.037 | 0.104 | -1.042 | 0.087 | -0.369 | -0.589 | 0.285 | -0.052 | 0.391 | -0.068 | -0.016 | 0.339 | 13.088 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 44 | 0.591 | 0.398 | -0.326 | 0.102 | 0.117 | 0.102 | -0.039 | -0.135 | 0.176 | 0.034 | 0.119 | 0.084 | -0.017 | 0.428 | 3.864 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X7_stage_drop | 44 | 0.591 | 0.391 | -0.326 | 0.098 | 0.117 | 0.098 | -0.043 | -0.135 | 0.176 | 0.026 | 0.119 | 0.075 | -0.012 | 0.394 | 3.886 | INCONCLUSIVE (too few trades) |
| E5_score4 | X2_target2R | 325 | 0.440 | 1.518 | -1.043 | 0.084 | -1.017 | 0.084 | -0.069 | -0.141 | 0.030 | 0.127 | 0.145 | 0.024 | 0.005 | 0.137 | 28.222 | REJECT |
| E3_stage2_transition | X7_stage_drop | 184 | 0.337 | 1.295 | -0.533 | 0.083 | -0.254 | 0.076 | -0.094 | -0.170 | 0.127 | 0.038 | 0.155 | 0.014 | -0.012 | 0.199 | 20.136 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 248 | 0.379 | 1.008 | -0.485 | 0.081 | -0.203 | 0.081 | -0.041 | -0.137 | 0.088 | 0.074 | 0.160 | 0.016 | -0.017 | 0.162 | 20.431 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 235 | 0.366 | 1.116 | -0.519 | 0.079 | -0.174 | 0.079 | -0.061 | -0.120 | 0.128 | 0.032 | 0.132 | 0.036 | -0.012 | 0.177 | 23.353 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 248 | 0.423 | 0.856 | -0.498 | 0.075 | -0.137 | 0.075 | -0.027 | -0.093 | 0.098 | 0.052 | 0.124 | 0.035 | -0.050 | 0.062 | 20.250 | PROMISING (not significant after correction) |
| E3_stage2_transition | X2_target2R | 159 | 0.428 | 1.508 | -0.998 | 0.074 | -1.016 | 0.074 | -0.124 | -0.283 | 0.146 | 0.001 | 0.144 | 0.001 | 0.005 | 0.196 | 29.824 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 184 | 0.310 | 1.114 | -0.413 | 0.060 | -0.208 | 0.053 | -0.099 | -0.178 | 0.144 | -0.026 | 0.200 | -0.078 | -0.017 | 0.182 | 15.277 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 227 | 0.423 | 0.885 | -0.554 | 0.055 | -0.131 | 0.055 | -0.067 | -0.130 | 0.115 | -0.002 | 0.101 | 0.018 | -0.016 | 0.189 | 18.436 | REJECT |
| E4_anchor_reclaim | X1_time10 | 235 | 0.579 | 0.556 | -0.660 | 0.043 | 0.142 | 0.043 | -0.059 | -0.105 | 0.036 | 0.050 | 0.023 | 0.060 | -0.033 | 0.129 | 9.183 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 184 | 0.337 | 0.888 | -0.420 | 0.021 | -0.205 | 0.021 | -0.097 | -0.159 | 0.093 | -0.052 | 0.096 | -0.053 | -0.050 | 0.078 | 15.185 | REJECT |
| E5_score4 | X7_stage_drop | 375 | 0.331 | 1.318 | -0.646 | 0.003 | -0.339 | 0.003 | -0.122 | -0.188 | 0.098 | -0.067 | 0.007 | 0.000 | -0.012 | 0.144 | 22.085 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 175 | 0.389 | 1.070 | -0.677 | 0.002 | -0.239 | 0.002 | -0.158 | -0.248 | 0.056 | -0.050 | 0.067 | -0.063 | -0.016 | 0.228 | 18.269 | REJECT |
| E5_score4 | X6_partial1R_then_line | 392 | 0.426 | 0.831 | -0.614 | 0.002 | -0.226 | 0.002 | -0.085 | -0.144 | 0.075 | -0.052 | 0.043 | -0.035 | -0.050 | 0.039 | 18.684 | REJECT |
| E5_score4 | X4_trendline_trail | 386 | 0.329 | 1.212 | -0.596 | -0.001 | -0.325 | -0.001 | -0.118 | -0.211 | 0.067 | -0.053 | 0.027 | -0.025 | -0.017 | 0.134 | 19.630 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 80 | 0.312 | 2.541 | -1.161 | -0.004 | -1.062 | -0.004 | -0.415 | -0.601 | 0.015 | -0.021 | 0.144 | -0.094 | 0.037 | 0.383 | 12.412 | REJECT |
| E5_score4 | X3_target3R | 315 | 0.384 | 1.642 | -1.034 | -0.007 | -1.027 | -0.007 | -0.164 | -0.259 | -0.006 | -0.007 | 0.046 | -0.059 | 0.037 | 0.191 | 32.508 | REJECT |
| E3_stage2_transition | X1_time10 | 177 | 0.531 | 0.569 | -0.694 | -0.023 | 0.053 | -0.023 | -0.134 | -0.210 | -0.005 | -0.040 | 0.029 | -0.074 | -0.033 | 0.152 | 8.949 | REJECT |
| E5_score4 | X1_time10 | 438 | 0.527 | 0.635 | -0.773 | -0.030 | 0.036 | -0.030 | -0.108 | -0.165 | 0.029 | -0.072 | 0.044 | -0.099 | -0.033 | 0.079 | 8.765 | REJECT |
| E5_score4 | X5_chandelier3atr | 403 | 0.345 | 1.038 | -0.670 | -0.081 | -0.336 | -0.081 | -0.185 | -0.239 | 0.025 | -0.157 | -0.050 | -0.108 | -0.016 | 0.152 | 16.591 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 174 | 0.448 | 0.259 | -0.402 | -0.106 | -0.044 | -0.106 | -0.185 | -0.259 | -0.103 | -0.109 | -0.163 | -0.053 | -0.050 | 0.087 | 2.057 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 174 | 0.448 | 0.253 | -0.402 | -0.109 | -0.044 | -0.109 | -0.189 | -0.263 | -0.105 | -0.113 | -0.169 | -0.053 | -0.017 | 0.189 | 2.057 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 174 | 0.448 | 0.251 | -0.402 | -0.110 | -0.044 | -0.110 | -0.189 | -0.266 | -0.107 | -0.113 | -0.171 | -0.053 | -0.012 | 0.191 | 2.075 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 80 | 0.400 | 0.445 | -0.505 | -0.125 | -0.089 | -0.125 | -0.267 | -0.325 | -0.043 | -0.196 | -0.080 | -0.152 | -0.017 | 0.306 | 2.475 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 80 | 0.400 | 0.438 | -0.505 | -0.128 | -0.089 | -0.128 | -0.267 | -0.326 | -0.050 | -0.195 | -0.083 | -0.155 | -0.050 | 0.144 | 2.475 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 80 | 0.400 | 0.420 | -0.513 | -0.140 | -0.089 | -0.140 | -0.277 | -0.334 | -0.065 | -0.204 | -0.080 | -0.176 | -0.012 | 0.327 | 2.525 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 80 | 0.338 | 1.819 | -1.161 | -0.155 | -1.060 | -0.155 | -0.479 | -0.648 | -0.183 | -0.132 | -0.004 | -0.246 | 0.005 | 0.295 | 9.350 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 941 | 0.148 | 0.037 | 0.112 |
| X2_target2R | 956 | 0.102 | 0.005 | 0.097 |
| X5_chandelier3atr | 1,087 | 0.061 | -0.016 | 0.077 |
| X1_time10 | 1,134 | 0.039 | -0.033 | 0.071 |
| X7_stage_drop | 1,092 | 0.008 | -0.012 | 0.020 |
| X4_trendline_trail | 1,116 | 0.006 | -0.017 | 0.023 |
| X6_partial1R_then_line | 1,122 | -0.000 | -0.050 | 0.049 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.005 | 0.079 | -0.103 | 0.768 | 124,317 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.010 | 0.153 | -0.197 | 0.777 | 150,284 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.020 | 0.283 | -0.361 | 0.784 | 203,776 |
| E1b_trigger_counter_trend | X3_target3R | 0.005 | 0.063 | -0.114 | 0.551 | 118,931 |
| E1b_trigger_counter_trend | X3_target3R | 0.010 | 0.118 | -0.217 | 0.545 | 137,615 |
| E1b_trigger_counter_trend | X3_target3R | 0.020 | 0.206 | -0.397 | 0.518 | 170,482 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.038 | -0.061 | 0.621 | 111,082 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.073 | -0.119 | 0.619 | 122,263 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.138 | -0.226 | 0.611 | 144,391 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 18 | 0.196 | 26 | 0.037 | 0.159 | -0.285 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 15 | 0.355 | 26 | 0.101 | 0.254 | -0.962 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 41 | -0.250 | 133 | -0.065 | -0.185 | -0.590 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 35 | 0.538 | 126 | 0.407 | 0.130 | -1.063 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.282 | 51 | -0.036 | -0.247 | -0.634 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.234 | 51 | 0.296 | -0.530 | -1.947 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 120 | -0.036 | 64 | 0.240 | -0.276 | -0.967 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 114 | -0.066 | 61 | 0.128 | -0.194 | -0.705 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 175 | -0.030 | 73 | 0.347 | -0.377 | -0.939 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 159 | -0.058 | 68 | 0.317 | -0.375 | -0.807 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 287 | -0.125 | 99 | 0.359 | -0.485 | -1.060 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 302 | -0.141 | 101 | 0.098 | -0.239 | -0.651 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1b_trigger_counter_trend + X5_chandelier3atr)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.115 | -0.151 | 0.758 | 136,332 |
| Max 1 open per sector | 0.115 | -0.151 | 0.758 | 136,332 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 212 | 74.742 | 0.270 | 0.472 | 13 | 0.076 | -0.075 | 1.001 | 122,932 |
| 0.75% | 212 | 74.742 | 0.270 | 0.472 | 13 | 0.113 | -0.111 | 1.012 | 135,370 |
| 1.00% | 212 | 74.742 | 0.270 | 0.472 | 13 | 0.149 | -0.146 | 1.021 | 148,414 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.