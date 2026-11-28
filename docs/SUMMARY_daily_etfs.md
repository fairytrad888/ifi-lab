# IFI Lab results: daily · etfs
_Run 2026-11-28 19:42 UTC · 17 symbols · 2000-01-03 to 2026-11-27 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.009R, X2_target2R +0.102R, X3_target3R +0.134R, X4_trendline_trail -0.008R, X5_chandelier3atr +0.081R, X6_partial1R_then_line -0.023R, X7_stage_drop -0.003R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 138 | 0.442 | 2.164 | -1.017 | 0.389 | -1.011 | 0.389 | 0.108 | -0.023 | 0.330 | 0.461 | 0.475 | 0.293 | 0.134 | 0.374 | 28.819 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X3_target3R | 894 | 0.507 | 1.553 | -0.953 | 0.317 | 0.031 | 0.317 | 0.227 | 0.162 | 0.213 | 0.428 | 0.290 | 0.354 | 0.134 | 0.225 | 40.663 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 138 | 0.478 | 1.729 | -1.008 | 0.301 | -0.529 | 0.301 | 0.064 | -0.062 | 0.272 | 0.336 | 0.332 | 0.266 | 0.102 | 0.313 | 22.717 | REJECT |
| E1_trigger_with_trend | X1_time10 | 139 | 0.583 | 1.094 | -0.857 | 0.280 | 0.277 | 0.280 | 0.084 | -0.032 | 0.285 | 0.274 | 0.338 | 0.214 | 0.009 | 0.180 | 8.403 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X2_target2R | 895 | 0.517 | 1.383 | -0.953 | 0.256 | 0.129 | 0.256 | 0.171 | 0.118 | 0.200 | 0.316 | 0.245 | 0.271 | 0.102 | 0.180 | 36.597 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 699 | 0.386 | 1.815 | -0.758 | 0.236 | -0.391 | 0.231 | 0.103 | 0.039 | 0.113 | 0.406 | 0.319 | 0.134 | 0.081 | 0.183 | 21.860 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 138 | 0.471 | 1.329 | -0.793 | 0.206 | -0.061 | 0.206 | -0.002 | -0.133 | 0.190 | 0.226 | 0.252 | 0.155 | 0.081 | 0.341 | 19.884 | REJECT |
| E5_score4 | X3_target3R | 1451 | 0.431 | 1.799 | -0.999 | 0.206 | -1.012 | 0.206 | 0.131 | 0.068 | 0.130 | 0.288 | 0.124 | 0.318 | 0.134 | 0.207 | 34.828 | REJECT |
| E1b_trigger_counter_trend | X3_target3R | 675 | 0.400 | 2.044 | -1.020 | 0.206 | -1.009 | 0.206 | 0.082 | 0.003 | 0.107 | 0.338 | 0.304 | 0.084 | 0.134 | 0.247 | 28.818 | REJECT |
| E5_score4 | X2_target2R | 1540 | 0.462 | 1.570 | -1.001 | 0.186 | -1.005 | 0.186 | 0.119 | 0.081 | 0.123 | 0.252 | 0.151 | 0.232 | 0.102 | 0.164 | 29.701 | ADOPT |
| E4_anchor_reclaim | X5_chandelier3atr | 1030 | 0.451 | 1.075 | -0.576 | 0.170 | -0.131 | 0.170 | 0.102 | 0.053 | 0.129 | 0.213 | 0.171 | 0.168 | 0.081 | 0.168 | 23.657 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 1152 | 0.380 | 1.256 | -0.508 | 0.162 | -0.212 | 0.157 | 0.093 | 0.060 | 0.152 | 0.173 | 0.162 | 0.163 | -0.003 | 0.066 | 24.000 | ADOPT |
| E3_stage2_transition | X3_target3R | 656 | 0.422 | 1.727 | -0.999 | 0.152 | -1.010 | 0.152 | 0.034 | -0.048 | 0.129 | 0.177 | 0.098 | 0.222 | 0.134 | 0.242 | 34.649 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 1267 | 0.369 | 1.131 | -0.435 | 0.143 | -0.189 | 0.143 | 0.082 | 0.050 | 0.136 | 0.151 | 0.127 | 0.167 | -0.008 | 0.055 | 19.998 | ADOPT |
| E3_stage2_transition | X2_target2R | 660 | 0.445 | 1.532 | -0.998 | 0.129 | -1.008 | 0.129 | 0.027 | -0.045 | 0.102 | 0.159 | 0.092 | 0.177 | 0.102 | 0.201 | 30.644 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 678 | 0.426 | 1.658 | -1.025 | 0.119 | -1.008 | 0.119 | 0.012 | -0.046 | 0.014 | 0.261 | 0.160 | 0.067 | 0.102 | 0.196 | 24.285 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 1268 | 0.411 | 0.892 | -0.442 | 0.106 | -0.160 | 0.106 | 0.060 | 0.035 | 0.095 | 0.118 | 0.102 | 0.112 | -0.023 | 0.017 | 19.696 | ADOPT |
| E5_score4 | X5_chandelier3atr | 1795 | 0.412 | 1.162 | -0.662 | 0.089 | -0.230 | 0.089 | 0.032 | 0.001 | 0.048 | 0.132 | 0.059 | 0.131 | 0.081 | 0.145 | 21.037 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 702 | 0.513 | 0.872 | -0.749 | 0.082 | 0.014 | 0.082 | 0.007 | -0.049 | -0.013 | 0.214 | 0.159 | -0.012 | 0.009 | 0.083 | 8.430 | REJECT |
| E5_score4 | X7_stage_drop | 1803 | 0.358 | 1.320 | -0.631 | 0.067 | -0.307 | 0.063 | 0.005 | -0.023 | 0.037 | 0.098 | 0.028 | 0.122 | -0.003 | 0.052 | 23.018 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 1183 | 0.571 | 0.573 | -0.613 | 0.064 | 0.103 | 0.064 | 0.019 | -0.003 | 0.029 | 0.102 | 0.075 | 0.049 | 0.009 | 0.068 | 9.256 | REJECT |
| E3_stage2_transition | X7_stage_drop | 799 | 0.335 | 1.237 | -0.543 | 0.054 | -0.310 | 0.044 | -0.033 | -0.076 | 0.040 | 0.069 | 0.026 | 0.091 | -0.003 | 0.084 | 18.839 | REJECT |
| E5_score4 | X4_trendline_trail | 1906 | 0.357 | 1.179 | -0.575 | 0.051 | -0.283 | 0.051 | -0.002 | -0.025 | 0.026 | 0.077 | 0.009 | 0.112 | -0.008 | 0.044 | 20.098 | PROMISING (not significant after correction) |
| E5_score4 | X1_time10 | 2126 | 0.535 | 0.675 | -0.686 | 0.042 | 0.067 | 0.041 | 0.002 | -0.024 | -0.006 | 0.092 | 0.006 | 0.090 | 0.009 | 0.052 | 8.928 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 738 | 0.392 | 1.168 | -0.702 | 0.030 | -0.307 | 0.021 | -0.055 | -0.109 | -0.014 | 0.077 | 0.001 | 0.069 | 0.081 | 0.187 | 21.810 | REJECT |
| E5_score4 | X6_partial1R_then_line | 1927 | 0.420 | 0.873 | -0.590 | 0.025 | -0.224 | 0.025 | -0.015 | -0.035 | 0.003 | 0.048 | -0.018 | 0.085 | -0.023 | 0.011 | 19.388 | UNSTABLE (fails a split half) |
| E1_trigger_with_trend | X7_stage_drop | 154 | 0.429 | 0.511 | -0.344 | 0.023 | -0.079 | 0.023 | -0.075 | -0.110 | -0.013 | 0.068 | 0.020 | 0.026 | -0.003 | 0.189 | 4.325 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 154 | 0.429 | 0.504 | -0.343 | 0.020 | -0.076 | 0.020 | -0.077 | -0.115 | -0.019 | 0.069 | 0.024 | 0.016 | -0.008 | 0.177 | 4.065 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 755 | 0.499 | 0.336 | -0.319 | 0.008 | -0.002 | 0.008 | -0.026 | -0.049 | -0.024 | 0.053 | -0.001 | 0.019 | -0.008 | 0.080 | 2.297 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 755 | 0.499 | 0.330 | -0.314 | 0.008 | -0.002 | 0.008 | -0.026 | -0.045 | -0.023 | 0.050 | -0.003 | 0.021 | -0.023 | 0.030 | 2.297 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 755 | 0.498 | 0.336 | -0.320 | 0.007 | -0.002 | 0.007 | -0.027 | -0.052 | -0.024 | 0.050 | -0.003 | 0.018 | -0.003 | 0.094 | 2.339 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 154 | 0.429 | 0.455 | -0.343 | -0.001 | -0.076 | -0.001 | -0.084 | -0.116 | -0.032 | 0.039 | -0.003 | 0.002 | -0.023 | 0.110 | 4.065 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 799 | 0.315 | 0.867 | -0.412 | -0.008 | -0.249 | -0.016 | -0.076 | -0.118 | -0.022 | 0.006 | -0.019 | 0.005 | -0.008 | 0.069 | 13.454 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 799 | 0.337 | 0.733 | -0.408 | -0.024 | -0.227 | -0.024 | -0.076 | -0.108 | -0.042 | -0.005 | -0.035 | -0.010 | -0.023 | 0.031 | 13.360 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 337 | 0.487 | 0.501 | -0.529 | -0.028 | -0.008 | -0.028 | -0.107 | -0.144 | -0.000 | -0.056 | -0.026 | -0.030 | -0.003 | 0.138 | 2.457 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 337 | 0.490 | 0.480 | -0.532 | -0.036 | -0.007 | -0.036 | -0.113 | -0.157 | -0.017 | -0.056 | -0.042 | -0.026 | -0.008 | 0.111 | 2.288 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 337 | 0.496 | 0.449 | -0.517 | -0.039 | -0.001 | -0.039 | -0.110 | -0.144 | -0.021 | -0.057 | -0.054 | -0.013 | -0.023 | 0.057 | 2.288 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 337 | 0.258 | 2.609 | -0.981 | -0.054 | -1.023 | -0.054 | -0.247 | -0.397 | -0.289 | 0.191 | -0.109 | 0.037 | 0.081 | 0.239 | 14.347 | REJECT |
| E3_stage2_transition | X1_time10 | 771 | 0.484 | 0.559 | -0.687 | -0.084 | -0.034 | -0.084 | -0.135 | -0.171 | -0.114 | -0.051 | -0.102 | -0.059 | 0.009 | 0.078 | 8.879 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 333 | 0.264 | 2.620 | -1.090 | -0.109 | -1.031 | -0.109 | -0.285 | -0.404 | -0.261 | 0.045 | -0.134 | -0.070 | 0.134 | 0.290 | 14.748 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 334 | 0.314 | 1.920 | -1.082 | -0.138 | -1.028 | -0.138 | -0.290 | -0.395 | -0.280 | 0.007 | -0.146 | -0.125 | 0.102 | 0.235 | 11.180 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 337 | 0.356 | 1.298 | -1.013 | -0.190 | -1.021 | -0.190 | -0.330 | -0.398 | -0.355 | -0.019 | -0.202 | -0.171 | 0.009 | 0.121 | 6.537 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 4,147 | 0.202 | 0.134 | 0.068 |
| X2_target2R | 4,245 | 0.159 | 0.102 | 0.057 |
| X5_chandelier3atr | 4,737 | 0.112 | 0.081 | 0.031 |
| X7_stage_drop | 5,000 | 0.070 | -0.003 | 0.073 |
| X4_trendline_trail | 5,218 | 0.052 | -0.008 | 0.059 |
| X6_partial1R_then_line | 5,240 | 0.030 | -0.023 | 0.052 |
| X1_time10 | 5,258 | 0.025 | 0.009 | 0.016 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.010 | -0.047 | 0.219 | 130,598 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.020 | -0.091 | 0.215 | 166,867 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.036 | -0.176 | 0.207 | 256,654 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.027 | -0.127 | 0.214 | 206,134 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.052 | -0.249 | 0.211 | 394,387 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.096 | -0.465 | 0.206 | 1,176,289 |
| E1_trigger_with_trend | X2_target2R | 0.005 | 0.007 | -0.033 | 0.221 | 121,181 |
| E1_trigger_with_trend | X2_target2R | 0.010 | 0.014 | -0.066 | 0.216 | 144,745 |
| E1_trigger_with_trend | X2_target2R | 0.020 | 0.026 | -0.128 | 0.205 | 198,264 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 46 | 0.027 | 108 | 0.017 | 0.009 | -0.280 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 40 | -0.057 | 98 | 0.314 | -0.370 | -1.039 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 71 | 0.018 | 684 | 0.007 | 0.011 | -0.131 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 63 | 0.108 | 636 | 0.249 | -0.141 | -0.679 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.127 | 308 | -0.028 | -0.099 | -0.388 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.200 | 308 | -0.040 | -0.160 | -1.062 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 476 | 0.062 | 323 | -0.112 | 0.175 | 0.002 | FILTER HELPS |
| E3_stage2_transition | X5_chandelier3atr | 447 | 0.081 | 291 | -0.048 | 0.129 | -0.119 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 848 | 0.158 | 419 | 0.113 | 0.046 | -0.151 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 696 | 0.205 | 334 | 0.095 | 0.110 | -0.100 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 1373 | 0.057 | 533 | 0.037 | 0.020 | -0.147 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 1321 | 0.085 | 474 | 0.101 | -0.016 | -0.225 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.015 | -0.069 | 0.217 | 148,018 |
| Max 1 open per sector | 0.015 | -0.069 | 0.217 | 148,018 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 951 | 35.379 | 0.347 | 0.503 | 28 | 0.032 | -0.122 | 0.265 | 235,580 |
| 0.75% | 951 | 35.379 | 0.347 | 0.503 | 28 | 0.048 | -0.178 | 0.268 | 349,935 |
| 1.00% | 951 | 35.379 | 0.347 | 0.503 | 28 | 0.062 | -0.231 | 0.270 | 509,160 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.