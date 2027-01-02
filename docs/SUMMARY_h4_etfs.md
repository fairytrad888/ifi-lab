# IFI Lab results: h4 · etfs
_Run 2027-01-02 18:01 UTC · 16 symbols · 2023-11-10 to 2026-12-31 · split 2025-06-05 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.047R, X2_target2R +0.021R, X3_target3R +0.064R, X4_trendline_trail -0.018R, X5_chandelier3atr +0.003R, X6_partial1R_then_line -0.038R, X7_stage_drop -0.022R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 165 | 0.442 | 2.114 | -0.882 | 0.443 | -0.279 | 0.435 | 0.129 | -0.010 | 0.487 | 0.401 | 0.216 | 0.647 | 0.003 | 0.254 | 19.127 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X3_target3R | 161 | 0.435 | 2.388 | -1.119 | 0.405 | -1.031 | 0.405 | 0.125 | 0.004 | 0.574 | 0.247 | 0.277 | 0.521 | 0.064 | 0.281 | 23.571 | ADOPT |
| E2_exhaustion_confluence | X1_time10 | 87 | 0.425 | 2.136 | -1.063 | 0.297 | -1.024 | 0.297 | -0.096 | -0.452 | 0.223 | 0.352 | 0.617 | 0.111 | 0.047 | 0.290 | 6.885 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X3_target3R | 41 | 0.415 | 2.190 | -1.067 | 0.283 | -1.028 | 0.283 | -0.246 | -0.512 | 0.452 | 0.151 | 0.267 | 0.300 | 0.064 | 0.510 | 23.805 | INCONCLUSIVE (too few trades) |
| E2_exhaustion_confluence | X5_chandelier3atr | 87 | 0.356 | 2.551 | -1.023 | 0.251 | -0.977 | 0.235 | -0.204 | -0.434 | 0.285 | 0.225 | 0.429 | 0.147 | 0.003 | 0.366 | 13.839 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 167 | 0.551 | 1.188 | -0.926 | 0.239 | 0.142 | 0.239 | 0.027 | -0.083 | 0.382 | 0.097 | 0.111 | 0.356 | 0.047 | 0.251 | 8.210 | REJECT |
| E1_trigger_with_trend | X2_target2R | 42 | 0.476 | 1.692 | -1.105 | 0.227 | -0.683 | 0.227 | -0.208 | -0.437 | 0.483 | 0.015 | 0.205 | 0.249 | 0.021 | 0.401 | 18.667 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X1_time10 | 42 | 0.595 | 1.056 | -1.037 | 0.209 | 0.498 | 0.209 | -0.133 | -0.307 | 0.488 | -0.022 | 0.278 | 0.140 | 0.047 | 0.417 | 8.500 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X3_target3R | 203 | 0.448 | 1.577 | -0.946 | 0.185 | -0.246 | 0.185 | -0.005 | -0.149 | 0.205 | 0.167 | 0.241 | 0.138 | 0.064 | 0.266 | 40.744 | REJECT |
| E1_trigger_with_trend | X5_chandelier3atr | 42 | 0.500 | 1.305 | -0.959 | 0.173 | 0.036 | 0.173 | -0.232 | -0.426 | 0.442 | -0.050 | 0.135 | 0.210 | 0.003 | 0.498 | 17.119 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X2_target2R | 204 | 0.461 | 1.448 | -0.940 | 0.160 | -0.171 | 0.160 | -0.014 | -0.120 | 0.170 | 0.152 | 0.195 | 0.131 | 0.021 | 0.194 | 36.475 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 161 | 0.441 | 1.756 | -1.119 | 0.149 | -1.031 | 0.149 | -0.073 | -0.207 | 0.284 | 0.022 | 0.026 | 0.259 | 0.021 | 0.211 | 18.466 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 45 | 0.622 | 0.389 | -0.307 | 0.126 | 0.142 | 0.126 | -0.009 | -0.090 | 0.203 | 0.059 | 0.116 | 0.137 | -0.038 | 0.223 | 3.800 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X4_trendline_trail | 45 | 0.600 | 0.396 | -0.326 | 0.107 | 0.123 | 0.107 | -0.038 | -0.122 | 0.176 | 0.047 | 0.119 | 0.095 | -0.018 | 0.331 | 3.822 | INCONCLUSIVE (too few trades) |
| E2_exhaustion_confluence | X3_target3R | 86 | 0.337 | 2.558 | -1.141 | 0.106 | -1.059 | 0.106 | -0.263 | -0.446 | 0.015 | 0.174 | 0.314 | -0.017 | 0.064 | 0.372 | 13.302 | REJECT |
| E1_trigger_with_trend | X7_stage_drop | 45 | 0.600 | 0.389 | -0.326 | 0.103 | 0.123 | 0.103 | -0.041 | -0.123 | 0.176 | 0.039 | 0.119 | 0.087 | -0.022 | 0.374 | 3.844 | INCONCLUSIVE (too few trades) |
| E3_stage2_transition | X3_target3R | 164 | 0.396 | 1.710 | -0.982 | 0.085 | -1.018 | 0.085 | -0.123 | -0.269 | 0.180 | -0.008 | 0.138 | 0.027 | 0.064 | 0.281 | 33.055 | REJECT |
| E3_stage2_transition | X7_stage_drop | 194 | 0.330 | 1.264 | -0.531 | 0.062 | -0.254 | 0.055 | -0.108 | -0.220 | 0.116 | 0.009 | 0.123 | -0.001 | -0.022 | 0.157 | 19.582 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 259 | 0.367 | 0.997 | -0.485 | 0.059 | -0.205 | 0.059 | -0.059 | -0.137 | 0.087 | 0.033 | 0.140 | -0.006 | -0.018 | 0.136 | 20.058 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 259 | 0.409 | 0.848 | -0.497 | 0.053 | -0.168 | 0.053 | -0.041 | -0.099 | 0.097 | 0.013 | 0.105 | 0.012 | -0.038 | 0.052 | 19.884 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X7_stage_drop | 246 | 0.350 | 1.115 | -0.519 | 0.053 | -0.184 | 0.053 | -0.082 | -0.147 | 0.126 | -0.014 | 0.110 | 0.007 | -0.022 | 0.131 | 22.862 | REJECT |
| E3_stage2_transition | X2_target2R | 167 | 0.413 | 1.499 | -0.985 | 0.041 | -1.017 | 0.041 | -0.151 | -0.259 | 0.144 | -0.058 | 0.092 | -0.014 | 0.021 | 0.213 | 29.323 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 194 | 0.304 | 1.090 | -0.418 | 0.040 | -0.208 | 0.034 | -0.110 | -0.216 | 0.133 | -0.051 | 0.168 | -0.090 | -0.018 | 0.156 | 14.954 | REJECT |
| E5_score4 | X2_target2R | 347 | 0.418 | 1.514 | -1.035 | 0.030 | -1.021 | 0.030 | -0.108 | -0.182 | 0.073 | -0.002 | 0.106 | -0.045 | 0.021 | 0.155 | 27.179 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 238 | 0.403 | 0.885 | -0.553 | 0.027 | -0.169 | 0.027 | -0.089 | -0.156 | 0.113 | -0.049 | 0.075 | -0.011 | 0.003 | 0.218 | 18.113 | REJECT |
| E4_anchor_reclaim | X1_time10 | 246 | 0.561 | 0.551 | -0.654 | 0.022 | 0.105 | 0.022 | -0.077 | -0.136 | 0.041 | 0.005 | 0.007 | 0.034 | 0.047 | 0.211 | 9.167 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 194 | 0.330 | 0.877 | -0.425 | 0.005 | -0.205 | 0.005 | -0.107 | -0.212 | 0.084 | -0.073 | 0.074 | -0.066 | -0.038 | 0.077 | 14.866 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 185 | 0.378 | 1.049 | -0.677 | -0.024 | -0.241 | -0.024 | -0.173 | -0.248 | 0.072 | -0.113 | 0.030 | -0.080 | 0.003 | 0.251 | 17.816 | REJECT |
| E5_score4 | X6_partial1R_then_line | 416 | 0.409 | 0.825 | -0.613 | -0.025 | -0.255 | -0.025 | -0.113 | -0.164 | 0.063 | -0.088 | 0.027 | -0.072 | -0.038 | 0.039 | 18.048 | REJECT |
| E5_score4 | X7_stage_drop | 399 | 0.313 | 1.316 | -0.643 | -0.029 | -0.343 | -0.029 | -0.152 | -0.217 | 0.093 | -0.117 | -0.012 | -0.045 | -0.022 | 0.102 | 21.251 | REJECT |
| E5_score4 | X4_trendline_trail | 410 | 0.315 | 1.201 | -0.595 | -0.030 | -0.334 | -0.030 | -0.143 | -0.195 | 0.055 | -0.091 | 0.009 | -0.063 | -0.018 | 0.089 | 18.932 | REJECT |
| E3_stage2_transition | X1_time10 | 187 | 0.513 | 0.572 | -0.685 | -0.040 | 0.024 | -0.040 | -0.152 | -0.217 | 0.008 | -0.085 | 0.007 | -0.089 | 0.047 | 0.235 | 8.877 | REJECT |
| E5_score4 | X3_target3R | 336 | 0.366 | 1.644 | -1.030 | -0.051 | -1.027 | -0.051 | -0.202 | -0.285 | 0.012 | -0.099 | 0.022 | -0.123 | 0.064 | 0.206 | 31.283 | REJECT |
| E5_score4 | X1_time10 | 462 | 0.511 | 0.629 | -0.780 | -0.060 | 0.015 | -0.060 | -0.139 | -0.189 | 0.045 | -0.137 | 0.021 | -0.135 | 0.047 | 0.162 | 8.712 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 86 | 0.360 | 1.853 | -1.140 | -0.061 | -1.056 | -0.061 | -0.371 | -0.536 | -0.183 | 0.030 | 0.113 | -0.165 | 0.021 | 0.294 | 10.128 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 87 | 0.414 | 0.491 | -0.500 | -0.090 | -0.071 | -0.090 | -0.232 | -0.328 | -0.043 | -0.124 | -0.052 | -0.112 | -0.018 | 0.252 | 2.425 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 87 | 0.414 | 0.485 | -0.500 | -0.092 | -0.071 | -0.092 | -0.231 | -0.331 | -0.050 | -0.124 | -0.055 | -0.114 | -0.038 | 0.142 | 2.425 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 178 | 0.461 | 0.270 | -0.402 | -0.093 | -0.037 | -0.093 | -0.172 | -0.228 | -0.103 | -0.083 | -0.153 | -0.039 | -0.038 | 0.072 | 2.056 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 178 | 0.461 | 0.264 | -0.402 | -0.096 | -0.037 | -0.096 | -0.176 | -0.234 | -0.105 | -0.087 | -0.160 | -0.039 | -0.018 | 0.157 | 2.056 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 178 | 0.461 | 0.262 | -0.402 | -0.097 | -0.037 | -0.097 | -0.176 | -0.234 | -0.107 | -0.087 | -0.161 | -0.039 | -0.022 | 0.163 | 2.073 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 87 | 0.414 | 0.469 | -0.507 | -0.103 | -0.071 | -0.103 | -0.243 | -0.332 | -0.065 | -0.132 | -0.052 | -0.133 | -0.022 | 0.262 | 2.471 | REJECT |
| E5_score4 | X5_chandelier3atr | 426 | 0.326 | 1.038 | -0.671 | -0.113 | -0.358 | -0.113 | -0.215 | -0.271 | 0.041 | -0.226 | -0.082 | -0.141 | 0.003 | 0.156 | 16.171 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 991 | 0.121 | 0.064 | 0.057 |
| X2_target2R | 1,007 | 0.078 | 0.021 | 0.057 |
| X5_chandelier3atr | 1,143 | 0.049 | 0.003 | 0.046 |
| X1_time10 | 1,191 | 0.038 | 0.047 | -0.010 |
| X7_stage_drop | 1,149 | -0.007 | -0.022 | 0.015 |
| X4_trendline_trail | 1,173 | -0.008 | -0.018 | 0.010 |
| X6_partial1R_then_line | 1,179 | -0.012 | -0.038 | 0.025 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.005 | 0.065 | -0.106 | 0.609 | 120,280 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.010 | 0.124 | -0.203 | 0.613 | 141,261 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.020 | 0.226 | -0.371 | 0.611 | 182,518 |
| E1b_trigger_counter_trend | X3_target3R | 0.005 | 0.062 | -0.114 | 0.541 | 119,249 |
| E1b_trigger_counter_trend | X3_target3R | 0.010 | 0.116 | -0.217 | 0.533 | 138,163 |
| E1b_trigger_counter_trend | X3_target3R | 0.020 | 0.200 | -0.397 | 0.503 | 171,053 |
| E2_exhaustion_confluence | X1_time10 | 0.005 | 0.034 | -0.063 | 0.550 | 110,532 |
| E2_exhaustion_confluence | X1_time10 | 0.010 | 0.066 | -0.122 | 0.540 | 120,811 |
| E2_exhaustion_confluence | X1_time10 | 0.020 | 0.120 | -0.233 | 0.515 | 139,861 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 18 | 0.196 | 27 | 0.048 | 0.148 | -0.303 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 15 | 0.355 | 27 | 0.071 | 0.284 | -0.921 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 41 | -0.250 | 137 | -0.049 | -0.201 | -0.595 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 35 | 0.538 | 130 | 0.418 | 0.120 | -1.131 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.282 | 58 | 0.006 | -0.289 | -0.654 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.234 | 58 | 0.493 | -0.727 | -2.071 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 120 | -0.036 | 74 | 0.164 | -0.201 | -0.869 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 114 | -0.066 | 71 | 0.043 | -0.109 | -0.662 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 175 | -0.030 | 84 | 0.244 | -0.274 | -0.778 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 159 | -0.058 | 79 | 0.197 | -0.255 | -0.709 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 287 | -0.125 | 123 | 0.194 | -0.319 | -0.765 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 302 | -0.141 | 124 | -0.047 | -0.094 | -0.469 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1b_trigger_counter_trend + X5_chandelier3atr)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.094 | -0.156 | 0.603 | 130,246 |
| Max 1 open per sector | 0.094 | -0.156 | 0.603 | 130,246 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 224 | 76.392 | 0.219 | 0.446 | 13 | 0.049 | -0.075 | 0.651 | 115,074 |
| 0.75% | 224 | 76.392 | 0.219 | 0.446 | 13 | 0.072 | -0.111 | 0.648 | 122,675 |
| 1.00% | 224 | 76.392 | 0.219 | 0.446 | 13 | 0.094 | -0.146 | 0.645 | 130,257 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.