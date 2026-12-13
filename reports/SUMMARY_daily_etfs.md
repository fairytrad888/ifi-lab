# IFI Lab results: daily · etfs
_Run 2026-12-13 04:03 UTC · 17 symbols · 2000-01-03 to 2026-12-11 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.027R, X2_target2R +0.098R, X3_target3R +0.140R, X4_trendline_trail +0.008R, X5_chandelier3atr +0.102R, X6_partial1R_then_line -0.011R, X7_stage_drop +0.017R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 138 | 0.442 | 2.164 | -1.017 | 0.389 | -1.011 | 0.389 | 0.108 | -0.023 | 0.330 | 0.461 | 0.475 | 0.293 | 0.140 | 0.387 | 28.819 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X3_target3R | 897 | 0.504 | 1.553 | -0.952 | 0.310 | 0.013 | 0.310 | 0.218 | 0.170 | 0.213 | 0.415 | 0.282 | 0.349 | 0.140 | 0.236 | 40.606 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 138 | 0.478 | 1.729 | -1.008 | 0.301 | -0.529 | 0.301 | 0.064 | -0.062 | 0.272 | 0.336 | 0.332 | 0.266 | 0.098 | 0.286 | 22.717 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X1_time10 | 139 | 0.583 | 1.094 | -0.857 | 0.280 | 0.277 | 0.280 | 0.084 | -0.032 | 0.285 | 0.274 | 0.338 | 0.214 | 0.027 | 0.199 | 8.403 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X2_target2R | 898 | 0.514 | 1.383 | -0.951 | 0.250 | 0.080 | 0.250 | 0.169 | 0.129 | 0.200 | 0.303 | 0.237 | 0.267 | 0.098 | 0.177 | 36.553 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 703 | 0.384 | 1.810 | -0.754 | 0.231 | -0.391 | 0.226 | 0.112 | 0.056 | 0.113 | 0.392 | 0.314 | 0.129 | 0.102 | 0.213 | 21.804 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 138 | 0.471 | 1.329 | -0.793 | 0.206 | -0.061 | 0.206 | -0.002 | -0.133 | 0.190 | 0.226 | 0.252 | 0.155 | 0.102 | 0.368 | 19.884 | REJECT |
| E5_score4 | X3_target3R | 1454 | 0.428 | 1.801 | -0.997 | 0.202 | -1.012 | 0.202 | 0.127 | 0.079 | 0.130 | 0.280 | 0.120 | 0.314 | 0.140 | 0.212 | 34.802 | REJECT |
| E1b_trigger_counter_trend | X3_target3R | 679 | 0.398 | 2.043 | -1.014 | 0.202 | -1.009 | 0.202 | 0.082 | 0.020 | 0.107 | 0.327 | 0.299 | 0.082 | 0.140 | 0.249 | 28.736 | REJECT |
| E5_score4 | X2_target2R | 1543 | 0.459 | 1.572 | -0.999 | 0.182 | -1.005 | 0.182 | 0.119 | 0.070 | 0.123 | 0.244 | 0.147 | 0.229 | 0.098 | 0.161 | 29.686 | ADOPT |
| E4_anchor_reclaim | X5_chandelier3atr | 1033 | 0.451 | 1.072 | -0.577 | 0.167 | -0.132 | 0.167 | 0.099 | 0.063 | 0.129 | 0.208 | 0.167 | 0.167 | 0.102 | 0.195 | 23.626 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 1155 | 0.380 | 1.252 | -0.509 | 0.160 | -0.212 | 0.155 | 0.089 | 0.055 | 0.152 | 0.168 | 0.158 | 0.163 | 0.017 | 0.085 | 23.973 | ADOPT |
| E3_stage2_transition | X3_target3R | 658 | 0.422 | 1.721 | -0.997 | 0.152 | -1.010 | 0.152 | 0.037 | -0.025 | 0.129 | 0.175 | 0.098 | 0.220 | 0.140 | 0.256 | 34.573 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 1270 | 0.369 | 1.128 | -0.436 | 0.142 | -0.189 | 0.142 | 0.080 | 0.052 | 0.136 | 0.148 | 0.125 | 0.167 | 0.008 | 0.070 | 19.981 | ADOPT |
| E3_stage2_transition | X2_target2R | 662 | 0.446 | 1.528 | -0.996 | 0.129 | -1.008 | 0.129 | 0.027 | -0.041 | 0.102 | 0.157 | 0.092 | 0.175 | 0.098 | 0.184 | 30.580 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 682 | 0.424 | 1.661 | -1.018 | 0.117 | -1.007 | 0.117 | 0.012 | -0.048 | 0.014 | 0.255 | 0.159 | 0.066 | 0.098 | 0.184 | 24.216 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 1271 | 0.411 | 0.889 | -0.443 | 0.104 | -0.161 | 0.104 | 0.059 | 0.026 | 0.095 | 0.115 | 0.099 | 0.112 | -0.011 | 0.030 | 19.681 | ADOPT |
| E5_score4 | X5_chandelier3atr | 1798 | 0.412 | 1.160 | -0.662 | 0.088 | -0.230 | 0.088 | 0.032 | -0.008 | 0.048 | 0.129 | 0.058 | 0.130 | 0.102 | 0.174 | 21.016 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 706 | 0.510 | 0.872 | -0.745 | 0.079 | 0.009 | 0.079 | -0.001 | -0.043 | -0.013 | 0.206 | 0.157 | -0.015 | 0.027 | 0.108 | 8.438 | REJECT |
| E5_score4 | X7_stage_drop | 1806 | 0.358 | 1.318 | -0.632 | 0.065 | -0.307 | 0.062 | 0.006 | -0.025 | 0.037 | 0.095 | 0.026 | 0.121 | 0.017 | 0.071 | 22.994 | REJECT |
| E4_anchor_reclaim | X1_time10 | 1186 | 0.571 | 0.572 | -0.614 | 0.063 | 0.103 | 0.062 | 0.020 | -0.007 | 0.029 | 0.099 | 0.073 | 0.049 | 0.027 | 0.086 | 9.257 | REJECT |
| E3_stage2_transition | X7_stage_drop | 801 | 0.336 | 1.233 | -0.543 | 0.054 | -0.298 | 0.044 | -0.028 | -0.073 | 0.040 | 0.068 | 0.026 | 0.090 | 0.017 | 0.103 | 18.815 | REJECT |
| E5_score4 | X4_trendline_trail | 1909 | 0.357 | 1.177 | -0.575 | 0.050 | -0.283 | 0.050 | -0.000 | -0.029 | 0.026 | 0.075 | 0.008 | 0.110 | 0.008 | 0.059 | 20.079 | REJECT |
| E5_score4 | X1_time10 | 2129 | 0.535 | 0.674 | -0.687 | 0.041 | 0.067 | 0.040 | 0.003 | -0.023 | -0.006 | 0.090 | 0.005 | 0.089 | 0.027 | 0.070 | 8.922 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 740 | 0.392 | 1.165 | -0.702 | 0.030 | -0.303 | 0.021 | -0.057 | -0.116 | -0.014 | 0.076 | 0.001 | 0.068 | 0.102 | 0.215 | 21.777 | REJECT |
| E5_score4 | X6_partial1R_then_line | 1930 | 0.420 | 0.871 | -0.590 | 0.024 | -0.225 | 0.024 | -0.016 | -0.034 | 0.003 | 0.046 | -0.018 | 0.084 | -0.011 | 0.022 | 19.370 | UNSTABLE (fails a split half) |
| E1_trigger_with_trend | X7_stage_drop | 154 | 0.429 | 0.511 | -0.344 | 0.023 | -0.079 | 0.023 | -0.075 | -0.110 | -0.013 | 0.068 | 0.020 | 0.026 | 0.017 | 0.209 | 4.325 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 154 | 0.429 | 0.504 | -0.343 | 0.020 | -0.076 | 0.020 | -0.077 | -0.115 | -0.019 | 0.069 | 0.024 | 0.016 | 0.008 | 0.209 | 4.065 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 759 | 0.501 | 0.334 | -0.319 | 0.008 | 0.000 | 0.008 | -0.025 | -0.047 | -0.024 | 0.053 | -0.001 | 0.019 | 0.008 | 0.090 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 759 | 0.501 | 0.328 | -0.313 | 0.008 | 0.000 | 0.008 | -0.024 | -0.045 | -0.023 | 0.050 | -0.003 | 0.021 | -0.011 | 0.043 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 759 | 0.499 | 0.334 | -0.319 | 0.007 | -0.002 | 0.007 | -0.027 | -0.049 | -0.024 | 0.050 | -0.002 | 0.018 | 0.017 | 0.106 | 2.337 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 154 | 0.429 | 0.455 | -0.343 | -0.001 | -0.076 | -0.001 | -0.084 | -0.116 | -0.032 | 0.039 | -0.003 | 0.002 | -0.011 | 0.122 | 4.065 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 801 | 0.316 | 0.865 | -0.412 | -0.009 | -0.249 | -0.016 | -0.074 | -0.103 | -0.022 | 0.006 | -0.019 | 0.005 | 0.008 | 0.093 | 13.444 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 801 | 0.337 | 0.731 | -0.408 | -0.024 | -0.227 | -0.024 | -0.073 | -0.098 | -0.042 | -0.005 | -0.035 | -0.011 | -0.011 | 0.045 | 13.351 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 338 | 0.488 | 0.499 | -0.529 | -0.027 | -0.007 | -0.027 | -0.102 | -0.154 | -0.000 | -0.055 | -0.026 | -0.028 | 0.017 | 0.158 | 2.456 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 338 | 0.491 | 0.479 | -0.532 | -0.035 | -0.004 | -0.035 | -0.109 | -0.163 | -0.017 | -0.055 | -0.042 | -0.025 | 0.008 | 0.130 | 2.287 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 338 | 0.497 | 0.447 | -0.517 | -0.038 | -0.001 | -0.038 | -0.105 | -0.153 | -0.021 | -0.055 | -0.054 | -0.012 | -0.011 | 0.073 | 2.287 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 338 | 0.257 | 2.609 | -0.978 | -0.055 | -1.023 | -0.055 | -0.256 | -0.356 | -0.289 | 0.188 | -0.109 | 0.035 | 0.102 | 0.276 | 14.337 | REJECT |
| E3_stage2_transition | X1_time10 | 773 | 0.484 | 0.558 | -0.686 | -0.084 | -0.034 | -0.084 | -0.138 | -0.168 | -0.114 | -0.051 | -0.102 | -0.059 | 0.027 | 0.101 | 8.881 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 334 | 0.263 | 2.620 | -1.086 | -0.110 | -1.030 | -0.110 | -0.289 | -0.363 | -0.261 | 0.043 | -0.134 | -0.071 | 0.140 | 0.295 | 14.737 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 335 | 0.313 | 1.920 | -1.078 | -0.138 | -1.028 | -0.138 | -0.295 | -0.393 | -0.280 | 0.005 | -0.146 | -0.126 | 0.098 | 0.220 | 11.179 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 338 | 0.355 | 1.298 | -1.010 | -0.191 | -1.021 | -0.191 | -0.329 | -0.405 | -0.355 | -0.021 | -0.202 | -0.172 | 0.027 | 0.144 | 6.547 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 4,160 | 0.199 | 0.140 | 0.058 |
| X2_target2R | 4,258 | 0.156 | 0.098 | 0.058 |
| X5_chandelier3atr | 4,750 | 0.110 | 0.102 | 0.008 |
| X7_stage_drop | 5,013 | 0.069 | 0.017 | 0.052 |
| X4_trendline_trail | 5,231 | 0.051 | 0.008 | 0.043 |
| X6_partial1R_then_line | 5,253 | 0.029 | -0.011 | 0.040 |
| X1_time10 | 5,271 | 0.024 | 0.027 | -0.003 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.010 | -0.047 | 0.219 | 130,598 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.020 | -0.091 | 0.215 | 166,867 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.036 | -0.176 | 0.207 | 256,654 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.027 | -0.117 | 0.230 | 204,572 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.052 | -0.223 | 0.232 | 388,357 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.095 | -0.428 | 0.221 | 1,139,701 |
| E1_trigger_with_trend | X2_target2R | 0.005 | 0.007 | -0.033 | 0.221 | 121,181 |
| E1_trigger_with_trend | X2_target2R | 0.010 | 0.014 | -0.066 | 0.216 | 144,745 |
| E1_trigger_with_trend | X2_target2R | 0.020 | 0.026 | -0.128 | 0.205 | 198,264 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 46 | 0.027 | 108 | 0.017 | 0.009 | -0.280 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 40 | -0.057 | 98 | 0.314 | -0.370 | -1.039 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 71 | 0.018 | 688 | 0.007 | 0.010 | -0.127 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 63 | 0.088 | 640 | 0.245 | -0.157 | -0.688 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.127 | 309 | -0.027 | -0.100 | -0.401 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.200 | 309 | -0.041 | -0.159 | -1.064 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 476 | 0.062 | 325 | -0.112 | 0.174 | -0.007 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 447 | 0.081 | 293 | -0.048 | 0.129 | -0.107 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 849 | 0.157 | 421 | 0.111 | 0.046 | -0.157 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 697 | 0.203 | 336 | 0.092 | 0.111 | -0.085 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 1373 | 0.056 | 536 | 0.034 | 0.022 | -0.145 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 1321 | 0.085 | 477 | 0.096 | -0.012 | -0.193 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.015 | -0.069 | 0.217 | 148,018 |
| Max 1 open per sector | 0.015 | -0.069 | 0.217 | 148,018 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 954 | 35.440 | 0.342 | 0.501 | 28 | 0.033 | -0.122 | 0.270 | 238,954 |
| 0.75% | 954 | 35.440 | 0.342 | 0.501 | 28 | 0.048 | -0.178 | 0.272 | 357,229 |
| 1.00% | 954 | 35.440 | 0.342 | 0.501 | 28 | 0.063 | -0.231 | 0.274 | 522,896 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.