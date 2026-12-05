# IFI Lab results: h4 · etfs
_Run 2026-12-05 20:04 UTC · 16 symbols · 2023-11-10 to 2026-12-04 · split 2025-05-23 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 -0.024R, X2_target2R +0.028R, X3_target3R +0.066R, X4_trendline_trail -0.031R, X5_chandelier3atr +0.003R, X6_partial1R_then_line -0.050R, X7_stage_drop -0.028R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 161 | 0.429 | 2.203 | -0.882 | 0.440 | -0.352 | 0.432 | 0.124 | -0.059 | 0.487 | 0.392 | 0.212 | 0.649 | 0.003 | 0.241 | 19.062 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X3_target3R | 158 | 0.430 | 2.449 | -1.114 | 0.419 | -1.032 | 0.419 | 0.132 | -0.059 | 0.574 | 0.269 | 0.278 | 0.547 | 0.066 | 0.282 | 22.696 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X3_target3R | 40 | 0.425 | 2.189 | -1.098 | 0.299 | -1.031 | 0.299 | -0.234 | -0.501 | 0.452 | 0.174 | 0.267 | 0.334 | 0.066 | 0.546 | 23.975 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X2_target2R | 41 | 0.488 | 1.691 | -1.140 | 0.241 | -1.016 | 0.241 | -0.199 | -0.489 | 0.483 | 0.032 | 0.204 | 0.279 | 0.028 | 0.435 | 18.707 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X3_target3R | 198 | 0.470 | 1.541 | -0.940 | 0.225 | -0.136 | 0.225 | 0.028 | -0.062 | 0.196 | 0.252 | 0.245 | 0.208 | 0.066 | 0.260 | 40.530 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 163 | 0.540 | 1.173 | -0.926 | 0.207 | 0.141 | 0.207 | -0.006 | -0.098 | 0.382 | 0.026 | 0.089 | 0.318 | -0.024 | 0.152 | 8.166 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X1_time10 | 41 | 0.585 | 1.082 | -1.037 | 0.203 | 0.561 | 0.203 | -0.156 | -0.334 | 0.488 | -0.043 | 0.278 | 0.125 | -0.024 | 0.329 | 8.463 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X5_chandelier3atr | 41 | 0.512 | 1.304 | -0.972 | 0.194 | 0.103 | 0.194 | -0.200 | -0.441 | 0.442 | -0.021 | 0.135 | 0.255 | 0.003 | 0.525 | 17.463 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X2_target2R | 199 | 0.482 | 1.403 | -0.934 | 0.194 | -0.068 | 0.194 | 0.018 | -0.086 | 0.160 | 0.224 | 0.182 | 0.204 | 0.028 | 0.193 | 36.352 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X2_target2R | 158 | 0.430 | 1.790 | -1.114 | 0.136 | -1.032 | 0.136 | -0.095 | -0.241 | 0.284 | -0.008 | 0.021 | 0.240 | 0.028 | 0.216 | 17.671 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 80 | 0.388 | 2.026 | -1.062 | 0.135 | -1.045 | 0.135 | -0.272 | -0.510 | 0.223 | 0.059 | 0.558 | -0.119 | -0.024 | 0.238 | 6.725 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 44 | 0.614 | 0.391 | -0.307 | 0.122 | 0.132 | 0.122 | -0.009 | -0.089 | 0.203 | 0.047 | 0.116 | 0.128 | -0.050 | 0.190 | 3.841 | INCONCLUSIVE (too few trades) |
| E2_exhaustion_confluence | X5_chandelier3atr | 80 | 0.325 | 2.482 | -1.037 | 0.107 | -1.043 | 0.090 | -0.368 | -0.587 | 0.285 | -0.047 | 0.397 | -0.068 | 0.003 | 0.345 | 13.338 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 44 | 0.591 | 0.398 | -0.326 | 0.102 | 0.117 | 0.102 | -0.039 | -0.135 | 0.176 | 0.034 | 0.118 | 0.084 | -0.031 | 0.352 | 3.864 | INCONCLUSIVE (too few trades) |
| E3_stage2_transition | X3_target3R | 160 | 0.412 | 1.647 | -0.986 | 0.100 | -1.017 | 0.100 | -0.123 | -0.269 | 0.183 | 0.019 | 0.157 | 0.040 | 0.066 | 0.290 | 32.737 | REJECT |
| E1_trigger_with_trend | X7_stage_drop | 44 | 0.591 | 0.391 | -0.326 | 0.098 | 0.117 | 0.098 | -0.043 | -0.135 | 0.176 | 0.027 | 0.118 | 0.075 | -0.028 | 0.337 | 3.886 | INCONCLUSIVE (too few trades) |
| E5_score4 | X2_target2R | 333 | 0.444 | 1.477 | -1.016 | 0.092 | -1.011 | 0.092 | -0.049 | -0.125 | 0.030 | 0.139 | 0.153 | 0.032 | 0.028 | 0.162 | 27.727 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 252 | 0.389 | 0.974 | -0.482 | 0.084 | -0.162 | 0.084 | -0.043 | -0.129 | 0.088 | 0.081 | 0.145 | 0.033 | -0.031 | 0.121 | 20.286 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 239 | 0.377 | 1.074 | -0.514 | 0.084 | -0.151 | 0.084 | -0.057 | -0.124 | 0.128 | 0.043 | 0.116 | 0.057 | -0.028 | 0.126 | 23.138 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 252 | 0.433 | 0.832 | -0.495 | 0.079 | -0.105 | 0.079 | -0.024 | -0.078 | 0.098 | 0.061 | 0.112 | 0.052 | -0.050 | 0.046 | 20.107 | PROMISING (not significant after correction) |
| E3_stage2_transition | X7_stage_drop | 187 | 0.337 | 1.270 | -0.540 | 0.070 | -0.256 | 0.063 | -0.120 | -0.189 | 0.124 | 0.015 | 0.122 | 0.018 | -0.028 | 0.151 | 19.797 | REJECT |
| E3_stage2_transition | X2_target2R | 162 | 0.432 | 1.444 | -0.989 | 0.062 | -1.014 | 0.062 | -0.131 | -0.277 | 0.146 | -0.019 | 0.108 | 0.014 | 0.028 | 0.223 | 29.259 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 232 | 0.427 | 0.866 | -0.546 | 0.057 | -0.109 | 0.057 | -0.061 | -0.134 | 0.115 | 0.004 | 0.086 | 0.033 | 0.003 | 0.200 | 18.302 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 187 | 0.316 | 1.083 | -0.417 | 0.056 | -0.208 | 0.049 | -0.111 | -0.182 | 0.143 | -0.032 | 0.185 | -0.071 | -0.031 | 0.148 | 15.155 | REJECT |
| E4_anchor_reclaim | X1_time10 | 241 | 0.568 | 0.561 | -0.654 | 0.037 | 0.139 | 0.037 | -0.057 | -0.107 | 0.036 | 0.037 | 0.013 | 0.056 | -0.024 | 0.120 | 9.178 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 187 | 0.342 | 0.867 | -0.424 | 0.018 | -0.205 | 0.018 | -0.105 | -0.166 | 0.093 | -0.057 | 0.083 | -0.047 | -0.050 | 0.072 | 15.064 | REJECT |
| E5_score4 | X7_stage_drop | 384 | 0.333 | 1.317 | -0.641 | 0.011 | -0.336 | 0.011 | -0.116 | -0.165 | 0.098 | -0.051 | 0.038 | -0.013 | -0.028 | 0.090 | 21.716 | REJECT |
| E5_score4 | X4_trendline_trail | 395 | 0.332 | 1.211 | -0.592 | 0.006 | -0.319 | 0.006 | -0.104 | -0.176 | 0.067 | -0.038 | 0.057 | -0.039 | -0.031 | 0.088 | 19.329 | REJECT |
| E5_score4 | X6_partial1R_then_line | 401 | 0.426 | 0.821 | -0.606 | 0.003 | -0.223 | 0.003 | -0.082 | -0.130 | 0.075 | -0.048 | 0.056 | -0.044 | -0.050 | 0.031 | 18.329 | REJECT |
| E5_score4 | X3_target3R | 323 | 0.387 | 1.608 | -1.013 | 0.001 | -1.024 | 0.001 | -0.150 | -0.249 | -0.006 | 0.007 | 0.050 | -0.047 | 0.066 | 0.221 | 31.805 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 178 | 0.393 | 1.035 | -0.673 | -0.001 | -0.231 | -0.001 | -0.154 | -0.257 | 0.067 | -0.066 | 0.048 | -0.050 | 0.003 | 0.231 | 17.949 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 80 | 0.312 | 2.536 | -1.162 | -0.006 | -1.062 | -0.006 | -0.417 | -0.607 | 0.015 | -0.024 | 0.150 | -0.100 | 0.066 | 0.391 | 12.662 | REJECT |
| E3_stage2_transition | X1_time10 | 180 | 0.533 | 0.555 | -0.698 | -0.030 | 0.053 | -0.030 | -0.141 | -0.209 | -0.004 | -0.055 | 0.002 | -0.062 | -0.024 | 0.151 | 8.883 | REJECT |
| E5_score4 | X1_time10 | 447 | 0.526 | 0.622 | -0.760 | -0.033 | 0.034 | -0.033 | -0.111 | -0.161 | 0.029 | -0.075 | 0.049 | -0.108 | -0.024 | 0.087 | 8.720 | REJECT |
| E5_score4 | X5_chandelier3atr | 412 | 0.347 | 1.018 | -0.662 | -0.079 | -0.318 | -0.079 | -0.178 | -0.236 | 0.025 | -0.151 | -0.040 | -0.113 | 0.003 | 0.153 | 16.340 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 174 | 0.448 | 0.259 | -0.401 | -0.105 | -0.044 | -0.105 | -0.185 | -0.258 | -0.103 | -0.107 | -0.161 | -0.053 | -0.050 | 0.071 | 2.057 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 174 | 0.448 | 0.253 | -0.401 | -0.108 | -0.044 | -0.108 | -0.187 | -0.262 | -0.105 | -0.111 | -0.168 | -0.053 | -0.031 | 0.162 | 2.057 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 174 | 0.448 | 0.251 | -0.401 | -0.109 | -0.044 | -0.109 | -0.188 | -0.265 | -0.107 | -0.111 | -0.169 | -0.053 | -0.028 | 0.144 | 2.075 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 80 | 0.412 | 0.436 | -0.517 | -0.124 | -0.089 | -0.124 | -0.266 | -0.322 | -0.043 | -0.194 | -0.075 | -0.154 | -0.031 | 0.242 | 2.475 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 80 | 0.412 | 0.429 | -0.517 | -0.127 | -0.089 | -0.127 | -0.267 | -0.324 | -0.050 | -0.193 | -0.078 | -0.156 | -0.050 | 0.124 | 2.475 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 80 | 0.412 | 0.412 | -0.525 | -0.139 | -0.089 | -0.139 | -0.277 | -0.334 | -0.065 | -0.203 | -0.075 | -0.177 | -0.028 | 0.243 | 2.525 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 80 | 0.338 | 1.826 | -1.161 | -0.153 | -1.060 | -0.153 | -0.474 | -0.646 | -0.183 | -0.127 | 0.002 | -0.246 | 0.028 | 0.316 | 9.600 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 959 | 0.145 | 0.066 | 0.078 |
| X2_target2R | 973 | 0.101 | 0.028 | 0.073 |
| X5_chandelier3atr | 1,104 | 0.061 | 0.003 | 0.059 |
| X1_time10 | 1,152 | 0.036 | -0.024 | 0.060 |
| X7_stage_drop | 1,108 | 0.011 | -0.028 | 0.039 |
| X4_trendline_trail | 1,132 | 0.009 | -0.031 | 0.040 |
| X6_partial1R_then_line | 1,138 | 0.001 | -0.050 | 0.051 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.005 | 0.080 | -0.103 | 0.775 | 124,759 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.010 | 0.155 | -0.197 | 0.785 | 151,346 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.020 | 0.287 | -0.361 | 0.795 | 206,628 |
| E1b_trigger_counter_trend | X3_target3R | 0.005 | 0.063 | -0.114 | 0.552 | 119,130 |
| E1b_trigger_counter_trend | X3_target3R | 0.010 | 0.119 | -0.217 | 0.547 | 138,092 |
| E1b_trigger_counter_trend | X3_target3R | 0.020 | 0.207 | -0.397 | 0.522 | 171,733 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.040 | -0.061 | 0.657 | 111,864 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.078 | -0.119 | 0.655 | 123,904 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.147 | -0.227 | 0.648 | 147,922 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 18 | 0.196 | 26 | 0.037 | 0.159 | -0.285 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 15 | 0.355 | 26 | 0.100 | 0.255 | -0.962 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 41 | -0.246 | 133 | -0.065 | -0.181 | -0.583 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 35 | 0.540 | 126 | 0.412 | 0.127 | -1.066 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.287 | 51 | -0.031 | -0.256 | -0.644 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.234 | 51 | 0.300 | -0.534 | -1.952 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 118 | -0.033 | 69 | 0.209 | -0.242 | -0.881 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 112 | -0.063 | 66 | 0.104 | -0.168 | -0.636 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 173 | -0.023 | 79 | 0.319 | -0.341 | -0.850 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 158 | -0.052 | 74 | 0.288 | -0.339 | -0.761 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 287 | -0.125 | 108 | 0.356 | -0.481 | -1.001 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 302 | -0.147 | 110 | 0.110 | -0.257 | -0.650 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1b_trigger_counter_trend + X5_chandelier3atr)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.116 | -0.151 | 0.765 | 137,057 |
| Max 1 open per sector | 0.116 | -0.151 | 0.765 | 137,057 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 218 | 76.269 | 0.259 | 0.468 | 13 | 0.060 | -0.075 | 0.795 | 118,119 |
| 0.75% | 218 | 76.269 | 0.259 | 0.468 | 13 | 0.089 | -0.111 | 0.800 | 127,638 |
| 1.00% | 218 | 76.269 | 0.259 | 0.468 | 13 | 0.118 | -0.146 | 0.803 | 137,414 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.