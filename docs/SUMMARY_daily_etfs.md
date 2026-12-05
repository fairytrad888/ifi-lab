# IFI Lab results: daily · etfs
_Run 2026-12-05 20:03 UTC · 17 symbols · 2000-01-03 to 2026-12-04 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.022R, X2_target2R +0.096R, X3_target3R +0.131R, X4_trendline_trail +0.001R, X5_chandelier3atr +0.100R, X6_partial1R_then_line -0.015R, X7_stage_drop +0.014R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 138 | 0.442 | 2.164 | -1.017 | 0.389 | -1.011 | 0.389 | 0.108 | -0.023 | 0.330 | 0.461 | 0.475 | 0.293 | 0.131 | 0.394 | 28.819 | REJECT |
| E4_anchor_reclaim | X3_target3R | 896 | 0.507 | 1.551 | -0.952 | 0.317 | 0.031 | 0.317 | 0.220 | 0.163 | 0.213 | 0.428 | 0.290 | 0.353 | 0.131 | 0.226 | 40.607 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 138 | 0.478 | 1.729 | -1.008 | 0.301 | -0.529 | 0.301 | 0.064 | -0.062 | 0.272 | 0.336 | 0.332 | 0.266 | 0.096 | 0.306 | 22.717 | REJECT |
| E1_trigger_with_trend | X1_time10 | 139 | 0.583 | 1.094 | -0.857 | 0.280 | 0.277 | 0.280 | 0.084 | -0.032 | 0.285 | 0.274 | 0.338 | 0.214 | 0.022 | 0.211 | 8.403 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X2_target2R | 897 | 0.517 | 1.382 | -0.951 | 0.256 | 0.129 | 0.256 | 0.173 | 0.121 | 0.200 | 0.316 | 0.245 | 0.271 | 0.096 | 0.170 | 36.550 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 703 | 0.385 | 1.809 | -0.753 | 0.234 | -0.387 | 0.229 | 0.115 | 0.057 | 0.113 | 0.400 | 0.318 | 0.131 | 0.100 | 0.216 | 21.771 | ADOPT |
| E5_score4 | X3_target3R | 1452 | 0.430 | 1.800 | -0.998 | 0.206 | -1.012 | 0.206 | 0.128 | 0.083 | 0.130 | 0.289 | 0.124 | 0.317 | 0.131 | 0.207 | 34.824 | REJECT |
| E1_trigger_with_trend | X5_chandelier3atr | 138 | 0.471 | 1.329 | -0.793 | 0.206 | -0.061 | 0.206 | -0.002 | -0.133 | 0.190 | 0.226 | 0.252 | 0.155 | 0.100 | 0.387 | 19.884 | REJECT |
| E1b_trigger_counter_trend | X3_target3R | 679 | 0.399 | 2.038 | -1.014 | 0.204 | -1.009 | 0.204 | 0.084 | 0.019 | 0.107 | 0.334 | 0.304 | 0.082 | 0.131 | 0.237 | 28.692 | REJECT |
| E5_score4 | X2_target2R | 1541 | 0.461 | 1.571 | -1.000 | 0.186 | -1.004 | 0.186 | 0.122 | 0.079 | 0.123 | 0.253 | 0.151 | 0.232 | 0.096 | 0.153 | 29.701 | ADOPT |
| E4_anchor_reclaim | X5_chandelier3atr | 1032 | 0.452 | 1.074 | -0.575 | 0.170 | -0.131 | 0.170 | 0.105 | 0.059 | 0.129 | 0.213 | 0.171 | 0.168 | 0.100 | 0.191 | 23.627 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 1154 | 0.380 | 1.254 | -0.508 | 0.162 | -0.211 | 0.157 | 0.090 | 0.055 | 0.152 | 0.173 | 0.162 | 0.163 | 0.014 | 0.084 | 23.972 | ADOPT |
| E3_stage2_transition | X3_target3R | 658 | 0.422 | 1.721 | -0.997 | 0.152 | -1.010 | 0.152 | 0.038 | -0.024 | 0.129 | 0.175 | 0.098 | 0.220 | 0.131 | 0.245 | 34.558 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 1269 | 0.370 | 1.130 | -0.435 | 0.143 | -0.189 | 0.143 | 0.084 | 0.039 | 0.136 | 0.152 | 0.127 | 0.167 | 0.001 | 0.060 | 19.979 | ADOPT |
| E3_stage2_transition | X2_target2R | 662 | 0.446 | 1.528 | -0.996 | 0.129 | -1.008 | 0.129 | 0.028 | -0.043 | 0.102 | 0.158 | 0.092 | 0.176 | 0.096 | 0.185 | 30.565 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 682 | 0.425 | 1.653 | -1.018 | 0.118 | -1.007 | 0.118 | 0.013 | -0.048 | 0.014 | 0.257 | 0.160 | 0.066 | 0.096 | 0.184 | 24.179 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 1270 | 0.411 | 0.891 | -0.442 | 0.106 | -0.160 | 0.106 | 0.062 | 0.041 | 0.095 | 0.118 | 0.102 | 0.112 | -0.015 | 0.029 | 19.678 | ADOPT |
| E5_score4 | X5_chandelier3atr | 1796 | 0.411 | 1.162 | -0.661 | 0.089 | -0.229 | 0.089 | 0.032 | 0.006 | 0.048 | 0.132 | 0.059 | 0.131 | 0.100 | 0.175 | 21.031 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 706 | 0.511 | 0.869 | -0.744 | 0.081 | 0.011 | 0.081 | -0.000 | -0.041 | -0.013 | 0.210 | 0.158 | -0.013 | 0.022 | 0.100 | 8.411 | REJECT |
| E5_score4 | X7_stage_drop | 1804 | 0.358 | 1.320 | -0.631 | 0.067 | -0.307 | 0.063 | 0.007 | -0.029 | 0.037 | 0.098 | 0.028 | 0.122 | 0.014 | 0.072 | 23.010 | REJECT |
| E4_anchor_reclaim | X1_time10 | 1185 | 0.571 | 0.573 | -0.612 | 0.065 | 0.103 | 0.064 | 0.018 | -0.016 | 0.029 | 0.102 | 0.075 | 0.049 | 0.022 | 0.083 | 9.250 | REJECT |
| E3_stage2_transition | X7_stage_drop | 801 | 0.336 | 1.233 | -0.543 | 0.054 | -0.298 | 0.044 | -0.028 | -0.072 | 0.040 | 0.068 | 0.026 | 0.090 | 0.014 | 0.101 | 18.803 | REJECT |
| E5_score4 | X4_trendline_trail | 1907 | 0.357 | 1.179 | -0.574 | 0.051 | -0.283 | 0.051 | 0.002 | -0.020 | 0.026 | 0.077 | 0.009 | 0.111 | 0.001 | 0.051 | 20.092 | PROMISING (not significant after correction) |
| E5_score4 | X1_time10 | 2127 | 0.535 | 0.675 | -0.685 | 0.042 | 0.067 | 0.041 | 0.001 | -0.019 | -0.006 | 0.092 | 0.006 | 0.090 | 0.022 | 0.068 | 8.925 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 740 | 0.392 | 1.164 | -0.701 | 0.030 | -0.303 | 0.021 | -0.058 | -0.116 | -0.014 | 0.076 | 0.001 | 0.068 | 0.100 | 0.203 | 21.764 | REJECT |
| E5_score4 | X6_partial1R_then_line | 1928 | 0.420 | 0.873 | -0.590 | 0.025 | -0.224 | 0.025 | -0.014 | -0.039 | 0.003 | 0.047 | -0.018 | 0.085 | -0.015 | 0.024 | 19.382 | UNSTABLE (fails a split half) |
| E1_trigger_with_trend | X7_stage_drop | 154 | 0.429 | 0.511 | -0.344 | 0.023 | -0.079 | 0.023 | -0.075 | -0.110 | -0.013 | 0.068 | 0.020 | 0.026 | 0.014 | 0.208 | 4.325 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 154 | 0.429 | 0.504 | -0.343 | 0.020 | -0.076 | 0.020 | -0.077 | -0.115 | -0.019 | 0.069 | 0.024 | 0.016 | 0.001 | 0.190 | 4.065 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 759 | 0.501 | 0.334 | -0.319 | 0.008 | 0.000 | 0.008 | -0.025 | -0.047 | -0.024 | 0.053 | -0.001 | 0.019 | 0.001 | 0.081 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 759 | 0.501 | 0.328 | -0.313 | 0.008 | 0.000 | 0.008 | -0.024 | -0.045 | -0.023 | 0.050 | -0.003 | 0.021 | -0.015 | 0.038 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 759 | 0.499 | 0.334 | -0.319 | 0.007 | -0.002 | 0.007 | -0.027 | -0.049 | -0.024 | 0.050 | -0.002 | 0.018 | 0.014 | 0.101 | 2.337 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 154 | 0.429 | 0.455 | -0.343 | -0.001 | -0.076 | -0.001 | -0.084 | -0.116 | -0.032 | 0.039 | -0.003 | 0.002 | -0.015 | 0.112 | 4.065 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 801 | 0.316 | 0.864 | -0.411 | -0.008 | -0.241 | -0.016 | -0.074 | -0.103 | -0.022 | 0.006 | -0.019 | 0.005 | 0.001 | 0.080 | 13.432 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 801 | 0.337 | 0.730 | -0.408 | -0.024 | -0.227 | -0.024 | -0.073 | -0.098 | -0.042 | -0.005 | -0.035 | -0.011 | -0.015 | 0.036 | 13.338 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 338 | 0.488 | 0.499 | -0.529 | -0.027 | -0.007 | -0.027 | -0.102 | -0.154 | -0.000 | -0.055 | -0.026 | -0.028 | 0.014 | 0.139 | 2.456 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 338 | 0.491 | 0.479 | -0.532 | -0.035 | -0.004 | -0.035 | -0.109 | -0.163 | -0.017 | -0.055 | -0.042 | -0.025 | 0.001 | 0.128 | 2.287 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 338 | 0.497 | 0.447 | -0.517 | -0.038 | -0.001 | -0.038 | -0.105 | -0.153 | -0.021 | -0.055 | -0.054 | -0.012 | -0.015 | 0.075 | 2.287 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 338 | 0.260 | 2.581 | -0.981 | -0.054 | -1.023 | -0.054 | -0.254 | -0.354 | -0.289 | 0.190 | -0.109 | 0.038 | 0.100 | 0.266 | 14.322 | REJECT |
| E3_stage2_transition | X1_time10 | 773 | 0.484 | 0.558 | -0.685 | -0.084 | -0.034 | -0.084 | -0.138 | -0.169 | -0.114 | -0.051 | -0.102 | -0.059 | 0.022 | 0.096 | 8.868 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 334 | 0.266 | 2.592 | -1.090 | -0.109 | -1.030 | -0.109 | -0.289 | -0.361 | -0.261 | 0.045 | -0.134 | -0.068 | 0.131 | 0.290 | 14.722 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 335 | 0.316 | 1.903 | -1.082 | -0.137 | -1.028 | -0.137 | -0.293 | -0.393 | -0.280 | 0.007 | -0.146 | -0.123 | 0.096 | 0.225 | 11.164 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 338 | 0.358 | 1.288 | -1.013 | -0.189 | -1.021 | -0.189 | -0.328 | -0.405 | -0.355 | -0.018 | -0.202 | -0.169 | 0.022 | 0.139 | 6.536 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 4,157 | 0.202 | 0.131 | 0.071 |
| X2_target2R | 4,255 | 0.159 | 0.096 | 0.063 |
| X5_chandelier3atr | 4,747 | 0.112 | 0.100 | 0.012 |
| X7_stage_drop | 5,010 | 0.070 | 0.014 | 0.056 |
| X4_trendline_trail | 5,228 | 0.052 | 0.001 | 0.051 |
| X6_partial1R_then_line | 5,250 | 0.030 | -0.015 | 0.044 |
| X1_time10 | 5,268 | 0.025 | 0.022 | 0.003 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.010 | -0.047 | 0.219 | 130,598 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.020 | -0.091 | 0.215 | 166,867 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.036 | -0.176 | 0.207 | 256,654 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.028 | -0.137 | 0.203 | 209,214 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.053 | -0.266 | 0.201 | 405,908 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.098 | -0.489 | 0.201 | 1,242,386 |
| E1_trigger_with_trend | X2_target2R | 0.005 | 0.007 | -0.033 | 0.221 | 121,181 |
| E1_trigger_with_trend | X2_target2R | 0.010 | 0.014 | -0.066 | 0.216 | 144,745 |
| E1_trigger_with_trend | X2_target2R | 0.020 | 0.026 | -0.128 | 0.205 | 198,264 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 46 | 0.027 | 108 | 0.017 | 0.009 | -0.280 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 40 | -0.057 | 98 | 0.314 | -0.370 | -1.039 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 71 | 0.018 | 688 | 0.007 | 0.010 | -0.127 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 63 | 0.108 | 640 | 0.247 | -0.139 | -0.682 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.127 | 309 | -0.027 | -0.100 | -0.401 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.200 | 309 | -0.040 | -0.160 | -1.066 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 476 | 0.062 | 325 | -0.112 | 0.174 | -0.007 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 447 | 0.081 | 293 | -0.048 | 0.129 | -0.108 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 849 | 0.158 | 420 | 0.113 | 0.045 | -0.143 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 697 | 0.205 | 335 | 0.096 | 0.109 | -0.091 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 1373 | 0.057 | 534 | 0.036 | 0.020 | -0.153 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 1321 | 0.085 | 475 | 0.100 | -0.015 | -0.198 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.015 | -0.069 | 0.217 | 148,018 |
| Max 1 open per sector | 0.015 | -0.069 | 0.217 | 148,018 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 953 | 35.428 | 0.347 | 0.503 | 28 | 0.034 | -0.122 | 0.276 | 243,840 |
| 0.75% | 953 | 35.428 | 0.347 | 0.503 | 28 | 0.050 | -0.178 | 0.279 | 368,142 |
| 1.00% | 953 | 35.428 | 0.347 | 0.503 | 28 | 0.065 | -0.231 | 0.281 | 544,110 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.