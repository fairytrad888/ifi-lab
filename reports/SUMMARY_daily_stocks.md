# IFI Lab results: daily · stocks
_Run 2026-12-05 20:03 UTC · 61 symbols · 2000-01-03 to 2026-12-04 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

> **Survivorship bias:** this stock list was chosen in 2026 from today's large caps, so random long entries earn money too. Judge stock setups by their edge over the random-entry control, not by raw expectancy.

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.038R, X2_target2R +0.101R, X3_target3R +0.160R, X4_trendline_trail +0.051R, X5_chandelier3atr +0.146R, X6_partial1R_then_line +0.003R, X7_stage_drop +0.070R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 523 | 0.409 | 2.301 | -1.042 | 0.326 | -1.019 | 0.326 | 0.174 | 0.108 | 0.278 | 0.379 | 0.355 | 0.296 | 0.160 | 0.292 | 26.862 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 525 | 0.432 | 1.683 | -0.777 | 0.286 | -0.264 | 0.272 | 0.140 | 0.053 | 0.210 | 0.371 | 0.380 | 0.191 | 0.146 | 0.325 | 20.074 | REJECT |
| E4_anchor_reclaim | X3_target3R | 3183 | 0.473 | 1.655 | -0.960 | 0.277 | -0.205 | 0.277 | 0.225 | 0.187 | 0.244 | 0.312 | 0.307 | 0.247 | 0.160 | 0.213 | 38.922 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 524 | 0.452 | 1.815 | -1.047 | 0.247 | -1.011 | 0.247 | 0.118 | 0.061 | 0.236 | 0.260 | 0.250 | 0.244 | 0.101 | 0.206 | 21.569 | ADOPT |
| E4_anchor_reclaim | X2_target2R | 3187 | 0.490 | 1.454 | -0.962 | 0.223 | -0.055 | 0.223 | 0.177 | 0.148 | 0.201 | 0.245 | 0.244 | 0.201 | 0.101 | 0.142 | 34.519 | ADOPT |
| E1b_trigger_counter_trend | X3_target3R | 2524 | 0.388 | 2.180 | -1.049 | 0.205 | -1.016 | 0.205 | 0.139 | 0.097 | 0.141 | 0.288 | 0.211 | 0.199 | 0.160 | 0.218 | 25.966 | REJECT |
| E5_score4 | X3_target3R | 5321 | 0.417 | 1.918 | -1.024 | 0.204 | -1.015 | 0.204 | 0.160 | 0.135 | 0.184 | 0.224 | 0.208 | 0.199 | 0.160 | 0.202 | 32.445 | ADOPT |
| E3_stage2_transition | X3_target3R | 2518 | 0.412 | 1.891 | -0.999 | 0.191 | -1.013 | 0.191 | 0.130 | 0.086 | 0.198 | 0.184 | 0.157 | 0.225 | 0.160 | 0.219 | 34.114 | REJECT |
| E5_score4 | X2_target2R | 5625 | 0.451 | 1.610 | -1.022 | 0.165 | -1.009 | 0.165 | 0.129 | 0.112 | 0.146 | 0.185 | 0.171 | 0.159 | 0.101 | 0.131 | 27.835 | ADOPT |
| E3_stage2_transition | X2_target2R | 2550 | 0.445 | 1.619 | -1.002 | 0.163 | -1.008 | 0.163 | 0.110 | 0.087 | 0.171 | 0.155 | 0.140 | 0.186 | 0.101 | 0.151 | 28.771 | ADOPT |
| E1_trigger_with_trend | X1_time10 | 527 | 0.539 | 0.965 | -0.775 | 0.163 | 0.118 | 0.163 | 0.072 | 0.022 | 0.150 | 0.176 | 0.165 | 0.160 | 0.038 | 0.137 | 8.660 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 3926 | 0.366 | 1.368 | -0.551 | 0.151 | -0.255 | 0.148 | 0.108 | 0.089 | 0.128 | 0.174 | 0.165 | 0.136 | 0.070 | 0.115 | 23.588 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 2611 | 0.380 | 1.742 | -0.825 | 0.149 | -0.446 | 0.146 | 0.085 | 0.046 | 0.046 | 0.288 | 0.165 | 0.135 | 0.146 | 0.214 | 19.537 | REJECT |
| E5_score4 | X7_stage_drop | 6425 | 0.353 | 1.586 | -0.646 | 0.141 | -0.305 | 0.132 | 0.099 | 0.079 | 0.132 | 0.152 | 0.133 | 0.149 | 0.070 | 0.104 | 22.573 | ADOPT |
| E3_stage2_transition | X5_chandelier3atr | 2870 | 0.392 | 1.379 | -0.665 | 0.137 | -0.280 | 0.131 | 0.084 | 0.044 | 0.130 | 0.145 | 0.097 | 0.177 | 0.146 | 0.217 | 20.594 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 2530 | 0.425 | 1.736 | -1.050 | 0.133 | -1.012 | 0.133 | 0.076 | 0.045 | 0.070 | 0.215 | 0.150 | 0.117 | 0.101 | 0.154 | 20.991 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 3591 | 0.419 | 1.130 | -0.596 | 0.128 | -0.197 | 0.126 | 0.090 | 0.063 | 0.088 | 0.167 | 0.146 | 0.109 | 0.146 | 0.207 | 21.612 | REJECT |
| E5_score4 | X4_trendline_trail | 6773 | 0.338 | 1.484 | -0.569 | 0.124 | -0.285 | 0.116 | 0.088 | 0.071 | 0.107 | 0.143 | 0.127 | 0.121 | 0.051 | 0.083 | 19.869 | ADOPT |
| E4_anchor_reclaim | X4_trendline_trail | 4300 | 0.335 | 1.283 | -0.474 | 0.115 | -0.252 | 0.113 | 0.080 | 0.054 | 0.087 | 0.143 | 0.124 | 0.106 | 0.051 | 0.091 | 19.726 | ADOPT |
| E5_score4 | X5_chandelier3atr | 6562 | 0.389 | 1.365 | -0.689 | 0.110 | -0.287 | 0.106 | 0.076 | 0.062 | 0.104 | 0.116 | 0.094 | 0.127 | 0.146 | 0.188 | 19.496 | REJECT |
| E3_stage2_transition | X7_stage_drop | 3135 | 0.318 | 1.441 | -0.515 | 0.108 | -0.283 | 0.103 | 0.059 | 0.031 | 0.110 | 0.106 | 0.063 | 0.153 | 0.070 | 0.123 | 18.270 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 1256 | 0.319 | 2.637 | -1.093 | 0.098 | -1.035 | 0.098 | -0.003 | -0.083 | 0.051 | 0.151 | 0.134 | 0.064 | 0.160 | 0.248 | 15.537 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 3140 | 0.287 | 1.285 | -0.387 | 0.093 | -0.223 | 0.088 | 0.049 | 0.030 | 0.081 | 0.106 | 0.065 | 0.121 | 0.051 | 0.097 | 13.739 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 1273 | 0.313 | 2.420 | -0.974 | 0.090 | -1.014 | 0.071 | -0.031 | -0.102 | 0.024 | 0.164 | 0.144 | 0.039 | 0.146 | 0.249 | 15.673 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 4306 | 0.383 | 0.954 | -0.477 | 0.072 | -0.217 | 0.072 | 0.046 | 0.028 | 0.048 | 0.095 | 0.078 | 0.065 | 0.003 | 0.028 | 19.337 | ADOPT |
| E1_trigger_with_trend | X7_stage_drop | 555 | 0.443 | 0.490 | -0.265 | 0.070 | -0.046 | 0.067 | 0.002 | -0.038 | 0.022 | 0.124 | 0.038 | 0.103 | 0.070 | 0.193 | 3.670 | REJECT |
| E5_score4 | X6_partial1R_then_line | 6864 | 0.411 | 0.976 | -0.575 | 0.063 | -0.212 | 0.063 | 0.040 | 0.026 | 0.048 | 0.080 | 0.066 | 0.060 | 0.003 | 0.023 | 19.056 | ADOPT |
| E1_trigger_with_trend | X4_trendline_trail | 555 | 0.445 | 0.465 | -0.261 | 0.062 | -0.044 | 0.059 | -0.003 | -0.044 | 0.005 | 0.126 | 0.039 | 0.086 | 0.051 | 0.159 | 3.240 | REJECT |
| E3_stage2_transition | X1_time10 | 3020 | 0.507 | 0.716 | -0.644 | 0.046 | 0.010 | 0.046 | 0.013 | -0.004 | 0.044 | 0.047 | 0.034 | 0.057 | 0.038 | 0.081 | 9.110 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 3140 | 0.328 | 0.928 | -0.387 | 0.044 | -0.203 | 0.044 | 0.016 | -0.002 | 0.035 | 0.054 | 0.027 | 0.060 | 0.003 | 0.032 | 13.477 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 3989 | 0.523 | 0.632 | -0.602 | 0.043 | 0.038 | 0.043 | 0.019 | 0.005 | 0.016 | 0.070 | 0.047 | 0.039 | 0.038 | 0.075 | 9.307 | REJECT |
| E5_score4 | X1_time10 | 7622 | 0.501 | 0.771 | -0.696 | 0.038 | 0.001 | 0.038 | 0.016 | 0.002 | 0.024 | 0.053 | 0.042 | 0.034 | 0.038 | 0.062 | 8.940 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 555 | 0.447 | 0.406 | -0.261 | 0.037 | -0.043 | 0.037 | -0.014 | -0.043 | -0.006 | 0.085 | -0.000 | 0.076 | 0.003 | 0.075 | 3.238 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 2624 | 0.481 | 0.963 | -0.824 | 0.035 | -0.057 | 0.035 | -0.009 | -0.031 | 0.007 | 0.072 | 0.040 | 0.030 | 0.038 | 0.086 | 8.341 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 1261 | 0.376 | 1.913 | -1.097 | 0.034 | -1.029 | 0.034 | -0.049 | -0.100 | -0.007 | 0.081 | 0.042 | 0.027 | 0.101 | 0.171 | 11.563 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 2810 | 0.452 | 0.354 | -0.320 | -0.015 | -0.037 | -0.015 | -0.034 | -0.043 | -0.016 | -0.015 | -0.003 | -0.026 | 0.070 | 0.127 | 2.234 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 2810 | 0.454 | 0.349 | -0.319 | -0.016 | -0.035 | -0.016 | -0.034 | -0.043 | -0.019 | -0.013 | -0.005 | -0.026 | 0.051 | 0.102 | 2.147 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 2810 | 0.457 | 0.340 | -0.319 | -0.018 | -0.033 | -0.018 | -0.035 | -0.044 | -0.019 | -0.016 | -0.009 | -0.026 | 0.003 | 0.034 | 2.147 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 1279 | 0.452 | 0.486 | -0.460 | -0.033 | -0.046 | -0.033 | -0.071 | -0.090 | -0.021 | -0.045 | -0.044 | -0.022 | 0.070 | 0.147 | 2.204 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 1279 | 0.451 | 0.472 | -0.460 | -0.039 | -0.046 | -0.039 | -0.075 | -0.097 | -0.034 | -0.045 | -0.047 | -0.032 | 0.051 | 0.133 | 2.098 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 1279 | 0.457 | 0.454 | -0.456 | -0.040 | -0.038 | -0.040 | -0.073 | -0.095 | -0.036 | -0.045 | -0.048 | -0.033 | 0.003 | 0.051 | 2.093 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 1273 | 0.390 | 1.394 | -0.969 | -0.049 | -0.756 | -0.050 | -0.125 | -0.174 | -0.041 | -0.056 | -0.016 | -0.078 | 0.038 | 0.103 | 7.124 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 15,325 | 0.213 | 0.160 | 0.052 |
| X2_target2R | 15,677 | 0.163 | 0.101 | 0.062 |
| X5_chandelier3atr | 17,432 | 0.128 | 0.146 | -0.018 |
| X7_stage_drop | 18,130 | 0.099 | 0.070 | 0.029 |
| X4_trendline_trail | 18,857 | 0.083 | 0.051 | 0.032 |
| X6_partial1R_then_line | 18,954 | 0.042 | 0.003 | 0.039 |
| X1_time10 | 19,055 | 0.037 | 0.038 | -0.000 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.021 | -0.100 | 0.212 | 175,132 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.040 | -0.191 | 0.211 | 287,979 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.073 | -0.349 | 0.208 | 653,634 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.005 | 0.020 | -0.080 | 0.251 | 170,751 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.010 | 0.038 | -0.157 | 0.245 | 274,684 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.020 | 0.070 | -0.298 | 0.234 | 608,166 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.029 | -0.119 | 0.243 | 215,370 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.056 | -0.225 | 0.248 | 431,593 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.104 | -0.404 | 0.257 | 1,422,028 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 236 | 0.056 | 319 | 0.066 | -0.010 | -0.190 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 225 | 0.072 | 300 | 0.447 | -0.375 | -0.823 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 747 | 0.004 | 2063 | -0.023 | 0.027 | -0.040 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 695 | 0.205 | 1916 | 0.129 | 0.076 | -0.150 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 314 | -0.086 | 965 | -0.024 | -0.062 | -0.180 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 311 | -0.003 | 962 | 0.120 | -0.122 | -0.521 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 1875 | 0.090 | 1265 | 0.096 | -0.006 | -0.134 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 1714 | 0.156 | 1156 | 0.109 | 0.047 | -0.106 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 2610 | 0.126 | 1690 | 0.099 | 0.027 | -0.082 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 2222 | 0.136 | 1369 | 0.114 | 0.022 | -0.089 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 4456 | 0.142 | 2317 | 0.090 | 0.053 | -0.047 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 4416 | 0.125 | 2146 | 0.079 | 0.045 | -0.060 | NO CLEAR EFFECT |

## P3 · Earnings drift (stocks)

| test | n | mean | mean_vs_spy | hit_vs_spy | ci_low |
|---|---|---|---|---|---|
| Positive earnings gap → hold 20 bars | 755 | 0.016 | 0.009 | 0.531 |  |
| IFI setups ≤20 bars after positive gap (R, X4) | 808 | 0.165 |  |  | 0.082 |
| Same setups at other times (R, X4) | 18049 | 0.079 |  |  | 0.062 |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.031 | -0.146 | 0.215 | 229,039 |
| Max 1 open per sector | 0.034 | -0.127 | 0.269 | 245,304 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 1278 | 47.510 | 0.280 | 0.461 | 14 | 0.043 | -0.078 | 0.555 | 313,332 |
| 0.75% | 1278 | 47.510 | 0.280 | 0.461 | 14 | 0.065 | -0.115 | 0.562 | 538,728 |
| 1.00% | 1278 | 47.510 | 0.280 | 0.461 | 14 | 0.086 | -0.151 | 0.568 | 909,328 |

## E6 · Playbook E4 after a positive earnings gap (stocks)

| group | n | expectancy | ci_low | verdict |
|---|---|---|---|---|
| E4 ≤20 bars after positive gap | 201 | 0.422 |  |  |
| E4 at other times | 2982 | 0.268 |  |  |
| Difference (95% CI low) | 3183 | 0.155 | -0.028 | NO CLEAR EFFECT |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.