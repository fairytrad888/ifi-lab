# IFI Lab results: daily · etfs
_Run 2026-12-19 16:42 UTC · 17 symbols · 2000-01-03 to 2026-12-18 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.000R, X2_target2R +0.081R, X3_target3R +0.118R, X4_trendline_trail -0.014R, X5_chandelier3atr +0.065R, X6_partial1R_then_line -0.028R, X7_stage_drop -0.013R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 138 | 0.442 | 2.164 | -1.017 | 0.389 | -1.011 | 0.389 | 0.108 | -0.023 | 0.330 | 0.461 | 0.475 | 0.293 | 0.118 | 0.372 | 28.819 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X3_target3R | 897 | 0.505 | 1.551 | -0.954 | 0.311 | 0.022 | 0.311 | 0.218 | 0.172 | 0.213 | 0.416 | 0.283 | 0.350 | 0.118 | 0.202 | 40.638 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 138 | 0.478 | 1.729 | -1.008 | 0.301 | -0.529 | 0.301 | 0.064 | -0.062 | 0.272 | 0.336 | 0.332 | 0.266 | 0.081 | 0.280 | 22.717 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X1_time10 | 139 | 0.583 | 1.094 | -0.857 | 0.280 | 0.277 | 0.280 | 0.084 | -0.032 | 0.285 | 0.274 | 0.338 | 0.214 | 0.000 | 0.180 | 8.403 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X2_target2R | 898 | 0.516 | 1.382 | -0.953 | 0.251 | 0.089 | 0.251 | 0.170 | 0.130 | 0.200 | 0.305 | 0.238 | 0.268 | 0.081 | 0.156 | 36.585 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 703 | 0.388 | 1.794 | -0.757 | 0.234 | -0.390 | 0.228 | 0.114 | 0.057 | 0.113 | 0.398 | 0.314 | 0.135 | 0.065 | 0.178 | 21.825 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 138 | 0.471 | 1.329 | -0.793 | 0.206 | -0.061 | 0.206 | -0.002 | -0.133 | 0.190 | 0.226 | 0.252 | 0.155 | 0.065 | 0.314 | 19.884 | REJECT |
| E1b_trigger_counter_trend | X3_target3R | 679 | 0.402 | 2.026 | -1.020 | 0.204 | -1.009 | 0.204 | 0.084 | 0.024 | 0.107 | 0.333 | 0.297 | 0.090 | 0.118 | 0.217 | 28.778 | REJECT |
| E5_score4 | X3_target3R | 1455 | 0.430 | 1.797 | -0.999 | 0.202 | -1.012 | 0.202 | 0.123 | 0.081 | 0.130 | 0.279 | 0.119 | 0.314 | 0.118 | 0.192 | 34.799 | ADOPT |
| E5_score4 | X2_target2R | 1544 | 0.460 | 1.569 | -1.002 | 0.182 | -1.006 | 0.182 | 0.117 | 0.082 | 0.123 | 0.244 | 0.147 | 0.229 | 0.081 | 0.142 | 29.687 | ADOPT |
| E4_anchor_reclaim | X5_chandelier3atr | 1033 | 0.451 | 1.073 | -0.577 | 0.167 | -0.132 | 0.167 | 0.099 | 0.063 | 0.129 | 0.209 | 0.167 | 0.169 | 0.065 | 0.170 | 23.636 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 1155 | 0.380 | 1.252 | -0.509 | 0.160 | -0.212 | 0.155 | 0.090 | 0.055 | 0.152 | 0.169 | 0.158 | 0.164 | -0.013 | 0.056 | 23.981 | ADOPT |
| E3_stage2_transition | X3_target3R | 658 | 0.424 | 1.717 | -0.999 | 0.153 | -1.010 | 0.153 | 0.038 | -0.023 | 0.129 | 0.177 | 0.098 | 0.222 | 0.118 | 0.226 | 34.588 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 1271 | 0.369 | 1.130 | -0.435 | 0.142 | -0.189 | 0.142 | 0.081 | 0.046 | 0.136 | 0.149 | 0.125 | 0.168 | -0.014 | 0.048 | 19.972 | ADOPT |
| E3_stage2_transition | X2_target2R | 662 | 0.447 | 1.524 | -0.998 | 0.130 | -1.008 | 0.130 | 0.029 | -0.039 | 0.102 | 0.160 | 0.092 | 0.178 | 0.081 | 0.175 | 30.595 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 682 | 0.430 | 1.643 | -1.025 | 0.121 | -1.007 | 0.121 | 0.016 | -0.045 | 0.014 | 0.264 | 0.160 | 0.073 | 0.081 | 0.172 | 24.252 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 1272 | 0.410 | 0.891 | -0.442 | 0.105 | -0.160 | 0.105 | 0.062 | 0.039 | 0.095 | 0.116 | 0.099 | 0.113 | -0.028 | 0.013 | 19.671 | ADOPT |
| E5_score4 | X5_chandelier3atr | 1799 | 0.411 | 1.161 | -0.663 | 0.087 | -0.230 | 0.087 | 0.031 | 0.003 | 0.048 | 0.128 | 0.056 | 0.130 | 0.065 | 0.137 | 21.008 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 706 | 0.510 | 0.872 | -0.745 | 0.079 | 0.009 | 0.079 | -0.001 | -0.043 | -0.013 | 0.206 | 0.157 | -0.015 | 0.000 | 0.077 | 8.439 | UNSTABLE (fails a split half) |
| E5_score4 | X7_stage_drop | 1807 | 0.357 | 1.318 | -0.632 | 0.065 | -0.308 | 0.062 | 0.005 | -0.031 | 0.037 | 0.095 | 0.026 | 0.121 | -0.013 | 0.043 | 22.986 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 1187 | 0.570 | 0.574 | -0.614 | 0.064 | 0.102 | 0.063 | 0.019 | -0.010 | 0.029 | 0.100 | 0.072 | 0.051 | 0.000 | 0.057 | 9.254 | PROMISING (not significant after correction) |
| E3_stage2_transition | X7_stage_drop | 801 | 0.336 | 1.234 | -0.542 | 0.054 | -0.298 | 0.044 | -0.028 | -0.072 | 0.040 | 0.070 | 0.026 | 0.091 | -0.013 | 0.072 | 18.823 | REJECT |
| E5_score4 | X4_trendline_trail | 1910 | 0.356 | 1.178 | -0.574 | 0.050 | -0.283 | 0.050 | 0.001 | -0.035 | 0.026 | 0.074 | 0.008 | 0.110 | -0.014 | 0.033 | 20.071 | PROMISING (not significant after correction) |
| E5_score4 | X1_time10 | 2130 | 0.534 | 0.675 | -0.686 | 0.040 | 0.066 | 0.040 | 0.000 | -0.027 | -0.006 | 0.089 | 0.005 | 0.088 | 0.000 | 0.041 | 8.920 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 740 | 0.393 | 1.162 | -0.702 | 0.031 | -0.303 | 0.022 | -0.057 | -0.115 | -0.014 | 0.078 | 0.001 | 0.070 | 0.065 | 0.174 | 21.791 | REJECT |
| E5_score4 | X6_partial1R_then_line | 1931 | 0.419 | 0.872 | -0.590 | 0.023 | -0.226 | 0.023 | -0.013 | -0.043 | 0.003 | 0.045 | -0.019 | 0.084 | -0.028 | 0.005 | 19.363 | UNSTABLE (fails a split half) |
| E1_trigger_with_trend | X7_stage_drop | 154 | 0.429 | 0.511 | -0.344 | 0.023 | -0.079 | 0.023 | -0.075 | -0.110 | -0.013 | 0.068 | 0.020 | 0.026 | -0.013 | 0.185 | 4.325 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 154 | 0.429 | 0.504 | -0.343 | 0.020 | -0.076 | 0.020 | -0.077 | -0.115 | -0.019 | 0.069 | 0.024 | 0.016 | -0.014 | 0.183 | 4.065 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 759 | 0.501 | 0.334 | -0.319 | 0.008 | 0.000 | 0.008 | -0.025 | -0.047 | -0.024 | 0.053 | -0.001 | 0.019 | -0.014 | 0.066 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 759 | 0.501 | 0.328 | -0.313 | 0.008 | 0.000 | 0.008 | -0.024 | -0.045 | -0.023 | 0.050 | -0.003 | 0.021 | -0.028 | 0.028 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 759 | 0.499 | 0.334 | -0.319 | 0.007 | -0.002 | 0.007 | -0.027 | -0.049 | -0.024 | 0.050 | -0.002 | 0.018 | -0.013 | 0.067 | 2.337 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 154 | 0.429 | 0.455 | -0.343 | -0.001 | -0.076 | -0.001 | -0.084 | -0.116 | -0.032 | 0.039 | -0.003 | 0.002 | -0.028 | 0.098 | 4.065 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 801 | 0.315 | 0.867 | -0.411 | -0.009 | -0.249 | -0.017 | -0.075 | -0.103 | -0.022 | 0.005 | -0.019 | 0.004 | -0.014 | 0.065 | 13.448 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 339 | 0.490 | 0.501 | -0.529 | -0.025 | -0.007 | -0.025 | -0.097 | -0.128 | -0.000 | -0.050 | -0.026 | -0.022 | -0.013 | 0.119 | 2.454 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 801 | 0.336 | 0.733 | -0.408 | -0.025 | -0.227 | -0.025 | -0.074 | -0.098 | -0.042 | -0.006 | -0.035 | -0.012 | -0.028 | 0.023 | 13.355 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 339 | 0.493 | 0.480 | -0.532 | -0.033 | -0.002 | -0.033 | -0.103 | -0.143 | -0.017 | -0.050 | -0.042 | -0.018 | -0.014 | 0.123 | 2.286 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 339 | 0.499 | 0.449 | -0.517 | -0.036 | -0.001 | -0.036 | -0.101 | -0.133 | -0.021 | -0.050 | -0.054 | -0.006 | -0.028 | 0.053 | 2.286 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 339 | 0.263 | 2.570 | -0.981 | -0.049 | -1.023 | -0.049 | -0.249 | -0.355 | -0.289 | 0.199 | -0.109 | 0.050 | 0.065 | 0.224 | 14.316 | REJECT |
| E3_stage2_transition | X1_time10 | 773 | 0.483 | 0.559 | -0.684 | -0.084 | -0.035 | -0.084 | -0.139 | -0.169 | -0.114 | -0.052 | -0.102 | -0.060 | 0.000 | 0.072 | 8.882 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 335 | 0.269 | 2.581 | -1.090 | -0.104 | -1.030 | -0.104 | -0.279 | -0.395 | -0.261 | 0.055 | -0.134 | -0.055 | 0.118 | 0.267 | 14.713 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 336 | 0.318 | 1.900 | -1.082 | -0.132 | -1.027 | -0.132 | -0.286 | -0.401 | -0.280 | 0.017 | -0.146 | -0.109 | 0.081 | 0.211 | 11.167 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 339 | 0.357 | 1.297 | -1.010 | -0.187 | -1.020 | -0.187 | -0.324 | -0.408 | -0.355 | -0.014 | -0.202 | -0.162 | 0.000 | 0.108 | 6.534 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 4,162 | 0.200 | 0.118 | 0.081 |
| X2_target2R | 4,260 | 0.158 | 0.081 | 0.077 |
| X5_chandelier3atr | 4,752 | 0.111 | 0.065 | 0.047 |
| X7_stage_drop | 5,015 | 0.069 | -0.013 | 0.082 |
| X4_trendline_trail | 5,234 | 0.051 | -0.014 | 0.065 |
| X6_partial1R_then_line | 5,256 | 0.029 | -0.028 | 0.057 |
| X1_time10 | 5,274 | 0.024 | 0.000 | 0.024 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.010 | -0.047 | 0.219 | 130,598 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.020 | -0.091 | 0.215 | 166,867 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.036 | -0.176 | 0.207 | 256,654 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.027 | -0.117 | 0.231 | 205,437 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.052 | -0.223 | 0.233 | 391,664 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.095 | -0.428 | 0.222 | 1,159,397 |
| E1_trigger_with_trend | X2_target2R | 0.005 | 0.007 | -0.033 | 0.221 | 121,181 |
| E1_trigger_with_trend | X2_target2R | 0.010 | 0.014 | -0.066 | 0.216 | 144,745 |
| E1_trigger_with_trend | X2_target2R | 0.020 | 0.026 | -0.128 | 0.205 | 198,264 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 46 | 0.027 | 108 | 0.017 | 0.009 | -0.280 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 40 | -0.057 | 98 | 0.314 | -0.370 | -1.039 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 71 | 0.018 | 688 | 0.007 | 0.010 | -0.127 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 63 | 0.088 | 640 | 0.248 | -0.160 | -0.690 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.127 | 310 | -0.024 | -0.103 | -0.436 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.200 | 310 | -0.035 | -0.166 | -1.083 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 476 | 0.062 | 325 | -0.113 | 0.175 | -0.006 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 447 | 0.081 | 293 | -0.046 | 0.127 | -0.110 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 849 | 0.157 | 422 | 0.113 | 0.044 | -0.147 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 697 | 0.203 | 336 | 0.093 | 0.110 | -0.087 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 1373 | 0.056 | 537 | 0.033 | 0.023 | -0.161 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 1321 | 0.085 | 478 | 0.095 | -0.010 | -0.187 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.015 | -0.069 | 0.217 | 148,018 |
| Max 1 open per sector | 0.015 | -0.069 | 0.217 | 148,018 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 954 | 35.415 | 0.343 | 0.502 | 28 | 0.033 | -0.122 | 0.270 | 239,543 |
| 0.75% | 954 | 35.415 | 0.343 | 0.502 | 28 | 0.049 | -0.178 | 0.272 | 358,564 |
| 1.00% | 954 | 35.415 | 0.343 | 0.502 | 28 | 0.064 | -0.231 | 0.275 | 525,525 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.