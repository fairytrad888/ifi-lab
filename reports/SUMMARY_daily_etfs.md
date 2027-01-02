# IFI Lab results: daily · etfs
_Run 2027-01-02 18:00 UTC · 17 symbols · 2000-01-03 to 2026-12-31 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.024R, X2_target2R +0.098R, X3_target3R +0.133R, X4_trendline_trail +0.005R, X5_chandelier3atr +0.099R, X6_partial1R_then_line -0.010R, X7_stage_drop +0.005R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 138 | 0.442 | 2.164 | -1.017 | 0.389 | -1.011 | 0.389 | 0.108 | -0.023 | 0.330 | 0.461 | 0.475 | 0.293 | 0.133 | 0.379 | 28.819 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X3_target3R | 899 | 0.502 | 1.556 | -0.948 | 0.309 | 0.009 | 0.309 | 0.214 | 0.153 | 0.213 | 0.410 | 0.280 | 0.349 | 0.133 | 0.221 | 40.598 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 138 | 0.478 | 1.729 | -1.008 | 0.301 | -0.529 | 0.301 | 0.064 | -0.062 | 0.272 | 0.336 | 0.332 | 0.266 | 0.098 | 0.308 | 22.717 | REJECT |
| E1_trigger_with_trend | X1_time10 | 139 | 0.583 | 1.094 | -0.857 | 0.280 | 0.277 | 0.280 | 0.084 | -0.032 | 0.285 | 0.274 | 0.338 | 0.214 | 0.024 | 0.207 | 8.403 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X2_target2R | 900 | 0.512 | 1.386 | -0.947 | 0.248 | 0.071 | 0.248 | 0.169 | 0.108 | 0.200 | 0.299 | 0.235 | 0.266 | 0.098 | 0.178 | 36.554 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 703 | 0.387 | 1.798 | -0.756 | 0.232 | -0.390 | 0.227 | 0.113 | 0.056 | 0.113 | 0.394 | 0.314 | 0.132 | 0.099 | 0.210 | 21.859 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 138 | 0.471 | 1.329 | -0.793 | 0.206 | -0.061 | 0.206 | -0.002 | -0.133 | 0.190 | 0.226 | 0.252 | 0.155 | 0.099 | 0.347 | 19.884 | REJECT |
| E1b_trigger_counter_trend | X3_target3R | 679 | 0.399 | 2.038 | -1.016 | 0.203 | -1.009 | 0.203 | 0.083 | 0.024 | 0.107 | 0.329 | 0.297 | 0.087 | 0.133 | 0.241 | 28.837 | REJECT |
| E5_score4 | X3_target3R | 1456 | 0.429 | 1.799 | -0.997 | 0.201 | -1.012 | 0.201 | 0.120 | 0.075 | 0.130 | 0.278 | 0.118 | 0.313 | 0.133 | 0.200 | 34.807 | ADOPT |
| E5_score4 | X2_target2R | 1545 | 0.460 | 1.570 | -1.000 | 0.181 | -1.006 | 0.181 | 0.114 | 0.088 | 0.123 | 0.242 | 0.146 | 0.228 | 0.098 | 0.158 | 29.698 | ADOPT |
| E4_anchor_reclaim | X5_chandelier3atr | 1035 | 0.449 | 1.075 | -0.575 | 0.166 | -0.132 | 0.166 | 0.099 | 0.074 | 0.129 | 0.206 | 0.165 | 0.168 | 0.099 | 0.194 | 23.607 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 1157 | 0.379 | 1.252 | -0.509 | 0.160 | -0.212 | 0.154 | 0.086 | 0.053 | 0.152 | 0.167 | 0.157 | 0.164 | 0.005 | 0.067 | 23.952 | ADOPT |
| E3_stage2_transition | X3_target3R | 664 | 0.419 | 1.723 | -0.985 | 0.148 | -1.010 | 0.148 | 0.035 | -0.029 | 0.129 | 0.168 | 0.096 | 0.215 | 0.133 | 0.243 | 34.366 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 1273 | 0.368 | 1.130 | -0.435 | 0.142 | -0.189 | 0.142 | 0.081 | 0.047 | 0.136 | 0.148 | 0.124 | 0.168 | 0.005 | 0.069 | 19.951 | ADOPT |
| E3_stage2_transition | X2_target2R | 668 | 0.442 | 1.529 | -0.984 | 0.126 | -1.008 | 0.126 | 0.023 | -0.045 | 0.102 | 0.151 | 0.090 | 0.171 | 0.098 | 0.190 | 30.410 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 682 | 0.427 | 1.652 | -1.021 | 0.119 | -1.007 | 0.119 | 0.014 | -0.046 | 0.014 | 0.260 | 0.160 | 0.070 | 0.098 | 0.183 | 24.299 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 1274 | 0.410 | 0.891 | -0.442 | 0.104 | -0.160 | 0.104 | 0.059 | 0.043 | 0.095 | 0.114 | 0.098 | 0.113 | -0.010 | 0.031 | 19.651 | ADOPT |
| E5_score4 | X5_chandelier3atr | 1800 | 0.411 | 1.161 | -0.662 | 0.087 | -0.230 | 0.087 | 0.032 | -0.003 | 0.048 | 0.128 | 0.056 | 0.130 | 0.099 | 0.169 | 21.005 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 706 | 0.510 | 0.872 | -0.745 | 0.079 | 0.009 | 0.079 | -0.001 | -0.043 | -0.013 | 0.206 | 0.157 | -0.015 | 0.024 | 0.105 | 8.439 | REJECT |
| E5_score4 | X7_stage_drop | 1808 | 0.357 | 1.318 | -0.631 | 0.065 | -0.307 | 0.062 | 0.005 | -0.029 | 0.037 | 0.095 | 0.026 | 0.121 | 0.005 | 0.054 | 22.981 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 1189 | 0.569 | 0.574 | -0.613 | 0.063 | 0.102 | 0.062 | 0.017 | -0.012 | 0.029 | 0.098 | 0.071 | 0.051 | 0.024 | 0.089 | 9.250 | REJECT |
| E3_stage2_transition | X7_stage_drop | 808 | 0.333 | 1.234 | -0.539 | 0.052 | -0.295 | 0.042 | -0.033 | -0.069 | 0.040 | 0.064 | 0.025 | 0.087 | 0.005 | 0.082 | 18.730 | REJECT |
| E5_score4 | X4_trendline_trail | 1911 | 0.356 | 1.178 | -0.574 | 0.050 | -0.283 | 0.050 | 0.001 | -0.031 | 0.026 | 0.074 | 0.008 | 0.110 | 0.005 | 0.054 | 20.064 | REJECT |
| E5_score4 | X1_time10 | 2131 | 0.534 | 0.675 | -0.686 | 0.040 | 0.065 | 0.040 | 0.001 | -0.025 | -0.006 | 0.088 | 0.004 | 0.088 | 0.024 | 0.072 | 8.919 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 746 | 0.389 | 1.166 | -0.696 | 0.028 | -0.300 | 0.019 | -0.058 | -0.097 | -0.014 | 0.071 | -0.000 | 0.065 | 0.099 | 0.207 | 21.696 | REJECT |
| E5_score4 | X6_partial1R_then_line | 1932 | 0.419 | 0.872 | -0.589 | 0.023 | -0.225 | 0.023 | -0.014 | -0.039 | 0.003 | 0.045 | -0.019 | 0.084 | -0.010 | 0.024 | 19.357 | REJECT |
| E1_trigger_with_trend | X7_stage_drop | 154 | 0.429 | 0.511 | -0.344 | 0.023 | -0.079 | 0.023 | -0.075 | -0.110 | -0.013 | 0.068 | 0.020 | 0.026 | 0.005 | 0.183 | 4.325 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 154 | 0.429 | 0.504 | -0.343 | 0.020 | -0.076 | 0.020 | -0.077 | -0.115 | -0.019 | 0.069 | 0.024 | 0.016 | 0.005 | 0.190 | 4.065 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 759 | 0.501 | 0.334 | -0.319 | 0.008 | 0.000 | 0.008 | -0.025 | -0.047 | -0.024 | 0.053 | -0.001 | 0.019 | 0.005 | 0.085 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 759 | 0.501 | 0.328 | -0.313 | 0.008 | 0.000 | 0.008 | -0.024 | -0.045 | -0.023 | 0.050 | -0.003 | 0.021 | -0.010 | 0.045 | 2.295 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 759 | 0.499 | 0.334 | -0.319 | 0.007 | -0.002 | 0.007 | -0.027 | -0.049 | -0.024 | 0.050 | -0.002 | 0.018 | 0.005 | 0.087 | 2.337 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 154 | 0.429 | 0.455 | -0.343 | -0.001 | -0.076 | -0.001 | -0.084 | -0.116 | -0.032 | 0.039 | -0.003 | 0.002 | -0.010 | 0.108 | 4.065 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 808 | 0.312 | 0.867 | -0.409 | -0.011 | -0.245 | -0.019 | -0.076 | -0.112 | -0.022 | 0.001 | -0.019 | 0.001 | 0.005 | 0.081 | 13.377 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 341 | 0.493 | 0.497 | -0.529 | -0.023 | -0.002 | -0.023 | -0.100 | -0.140 | -0.000 | -0.047 | -0.024 | -0.022 | 0.005 | 0.126 | 2.452 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 808 | 0.333 | 0.733 | -0.405 | -0.026 | -0.227 | -0.026 | -0.077 | -0.101 | -0.042 | -0.010 | -0.035 | -0.015 | -0.010 | 0.044 | 13.285 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 341 | 0.496 | 0.477 | -0.532 | -0.032 | -0.001 | -0.032 | -0.105 | -0.145 | -0.017 | -0.047 | -0.040 | -0.018 | 0.005 | 0.132 | 2.284 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 341 | 0.501 | 0.446 | -0.517 | -0.034 | 0.008 | -0.034 | -0.103 | -0.137 | -0.021 | -0.047 | -0.051 | -0.006 | -0.010 | 0.071 | 2.284 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 341 | 0.267 | 2.523 | -0.981 | -0.046 | -1.022 | -0.046 | -0.251 | -0.350 | -0.289 | 0.202 | -0.102 | 0.047 | 0.099 | 0.257 | 14.328 | REJECT |
| E3_stage2_transition | X1_time10 | 780 | 0.478 | 0.559 | -0.677 | -0.086 | -0.040 | -0.086 | -0.139 | -0.169 | -0.114 | -0.056 | -0.103 | -0.064 | 0.024 | 0.101 | 8.871 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 337 | 0.273 | 2.535 | -1.090 | -0.100 | -1.030 | -0.100 | -0.276 | -0.393 | -0.261 | 0.060 | -0.126 | -0.058 | 0.133 | 0.286 | 14.724 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 338 | 0.322 | 1.882 | -1.082 | -0.126 | -1.027 | -0.126 | -0.272 | -0.382 | -0.280 | 0.027 | -0.139 | -0.106 | 0.098 | 0.234 | 11.186 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 341 | 0.361 | 1.286 | -1.010 | -0.182 | -1.019 | -0.182 | -0.327 | -0.415 | -0.355 | -0.006 | -0.194 | -0.162 | 0.024 | 0.138 | 6.569 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 4,173 | 0.198 | 0.133 | 0.065 |
| X2_target2R | 4,271 | 0.156 | 0.098 | 0.059 |
| X5_chandelier3atr | 4,763 | 0.110 | 0.099 | 0.011 |
| X7_stage_drop | 5,027 | 0.069 | 0.005 | 0.063 |
| X4_trendline_trail | 5,246 | 0.051 | 0.005 | 0.046 |
| X6_partial1R_then_line | 5,268 | 0.029 | -0.010 | 0.038 |
| X1_time10 | 5,286 | 0.024 | 0.024 | -0.000 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.010 | -0.047 | 0.219 | 130,598 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.020 | -0.091 | 0.215 | 166,867 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.036 | -0.176 | 0.207 | 256,654 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.027 | -0.124 | 0.216 | 203,684 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.051 | -0.233 | 0.220 | 384,857 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.094 | -0.442 | 0.212 | 1,118,181 |
| E1_trigger_with_trend | X2_target2R | 0.005 | 0.007 | -0.033 | 0.221 | 121,181 |
| E1_trigger_with_trend | X2_target2R | 0.010 | 0.014 | -0.066 | 0.216 | 144,745 |
| E1_trigger_with_trend | X2_target2R | 0.020 | 0.026 | -0.128 | 0.205 | 198,264 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 46 | 0.027 | 108 | 0.017 | 0.009 | -0.280 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 40 | -0.057 | 98 | 0.314 | -0.370 | -1.039 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 71 | 0.018 | 688 | 0.007 | 0.010 | -0.127 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 63 | 0.088 | 640 | 0.246 | -0.158 | -0.689 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.127 | 312 | -0.023 | -0.104 | -0.404 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.200 | 312 | -0.031 | -0.169 | -1.032 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 476 | 0.062 | 332 | -0.115 | 0.178 | 0.008 | FILTER HELPS |
| E3_stage2_transition | X5_chandelier3atr | 447 | 0.081 | 299 | -0.051 | 0.132 | -0.099 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 850 | 0.156 | 423 | 0.112 | 0.044 | -0.133 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 698 | 0.202 | 337 | 0.092 | 0.110 | -0.094 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 1373 | 0.056 | 538 | 0.033 | 0.024 | -0.155 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 1321 | 0.085 | 479 | 0.094 | -0.009 | -0.191 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.015 | -0.069 | 0.217 | 148,018 |
| Max 1 open per sector | 0.015 | -0.069 | 0.217 | 148,018 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 956 | 35.442 | 0.341 | 0.499 | 28 | 0.033 | -0.122 | 0.273 | 242,290 |
| 0.75% | 956 | 35.442 | 0.341 | 0.499 | 28 | 0.049 | -0.178 | 0.276 | 364,712 |
| 1.00% | 956 | 35.442 | 0.341 | 0.499 | 28 | 0.064 | -0.231 | 0.278 | 537,500 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.