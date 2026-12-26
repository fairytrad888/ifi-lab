# IFI Lab results: h4 · etfs
_Run 2026-12-26 17:30 UTC · 16 symbols · 2023-11-10 to 2026-12-24 · split 2025-06-02 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 -0.068R, X2_target2R -0.038R, X3_target3R -0.009R, X4_trendline_trail -0.038R, X5_chandelier3atr -0.077R, X6_partial1R_then_line -0.063R, X7_stage_drop -0.042R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 165 | 0.442 | 2.143 | -0.882 | 0.456 | -0.279 | 0.448 | 0.141 | -0.005 | 0.487 | 0.426 | 0.229 | 0.660 | -0.077 | 0.180 | 18.921 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X3_target3R | 161 | 0.441 | 2.382 | -1.124 | 0.422 | -1.031 | 0.422 | 0.142 | 0.009 | 0.574 | 0.280 | 0.302 | 0.530 | -0.009 | 0.225 | 23.224 | ADOPT |
| E2_exhaustion_confluence | X5_chandelier3atr | 87 | 0.356 | 2.721 | -1.023 | 0.311 | -0.977 | 0.296 | -0.162 | -0.380 | 0.285 | 0.330 | 0.497 | 0.203 | -0.077 | 0.287 | 13.345 | PROMISING (not significant after correction) |
| E2_exhaustion_confluence | X1_time10 | 87 | 0.425 | 2.135 | -1.063 | 0.297 | -1.024 | 0.297 | -0.096 | -0.452 | 0.223 | 0.352 | 0.617 | 0.111 | -0.068 | 0.167 | 6.885 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X3_target3R | 41 | 0.439 | 2.077 | -1.098 | 0.296 | -1.028 | 0.296 | -0.217 | -0.512 | 0.452 | 0.174 | 0.267 | 0.326 | -0.009 | 0.446 | 23.610 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X2_target2R | 42 | 0.500 | 1.619 | -1.140 | 0.239 | -0.507 | 0.239 | -0.197 | -0.432 | 0.483 | 0.038 | 0.204 | 0.274 | -0.038 | 0.346 | 18.476 | INCONCLUSIVE (too few trades) |
| E1b_trigger_counter_trend | X1_time10 | 167 | 0.551 | 1.182 | -0.926 | 0.235 | 0.142 | 0.235 | 0.023 | -0.086 | 0.382 | 0.090 | 0.111 | 0.350 | -0.068 | 0.093 | 8.204 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X3_target3R | 199 | 0.467 | 1.547 | -0.967 | 0.208 | -0.173 | 0.208 | 0.017 | -0.078 | 0.196 | 0.219 | 0.243 | 0.179 | -0.009 | 0.198 | 40.985 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X1_time10 | 42 | 0.595 | 1.045 | -1.037 | 0.202 | 0.467 | 0.202 | -0.143 | -0.316 | 0.488 | -0.034 | 0.278 | 0.127 | -0.068 | 0.292 | 8.476 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X2_target2R | 200 | 0.480 | 1.409 | -0.961 | 0.177 | -0.125 | 0.177 | -0.006 | -0.092 | 0.160 | 0.191 | 0.179 | 0.175 | -0.038 | 0.126 | 36.825 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X5_chandelier3atr | 42 | 0.500 | 1.304 | -0.959 | 0.172 | 0.036 | 0.172 | -0.232 | -0.426 | 0.442 | -0.050 | 0.135 | 0.210 | -0.077 | 0.502 | 17.119 | INCONCLUSIVE (too few trades) |
| E1b_trigger_counter_trend | X2_target2R | 161 | 0.447 | 1.751 | -1.124 | 0.162 | -1.031 | 0.162 | -0.061 | -0.196 | 0.284 | 0.047 | 0.045 | 0.266 | -0.038 | 0.150 | 18.199 | PROMISING (not significant after correction) |
| E2_exhaustion_confluence | X3_target3R | 86 | 0.349 | 2.555 | -1.161 | 0.135 | -1.059 | 0.135 | -0.237 | -0.423 | 0.015 | 0.226 | 0.325 | 0.022 | -0.009 | 0.294 | 12.930 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 45 | 0.622 | 0.389 | -0.307 | 0.126 | 0.142 | 0.126 | -0.009 | -0.090 | 0.203 | 0.059 | 0.116 | 0.137 | -0.063 | 0.197 | 3.800 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X4_trendline_trail | 45 | 0.600 | 0.396 | -0.326 | 0.107 | 0.123 | 0.107 | -0.038 | -0.122 | 0.176 | 0.047 | 0.118 | 0.095 | -0.038 | 0.383 | 3.822 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X7_stage_drop | 45 | 0.600 | 0.389 | -0.326 | 0.103 | 0.123 | 0.103 | -0.041 | -0.123 | 0.176 | 0.039 | 0.118 | 0.087 | -0.042 | 0.402 | 3.844 | INCONCLUSIVE (too few trades) |
| E3_stage2_transition | X3_target3R | 161 | 0.404 | 1.691 | -0.988 | 0.094 | -1.019 | 0.094 | -0.136 | -0.285 | 0.183 | 0.007 | 0.153 | 0.030 | -0.009 | 0.225 | 33.056 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 253 | 0.383 | 0.978 | -0.482 | 0.078 | -0.195 | 0.078 | -0.045 | -0.110 | 0.088 | 0.068 | 0.140 | 0.025 | -0.038 | 0.136 | 20.352 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 240 | 0.367 | 1.091 | -0.512 | 0.076 | -0.168 | 0.076 | -0.058 | -0.139 | 0.128 | 0.028 | 0.109 | 0.048 | -0.042 | 0.131 | 23.225 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 253 | 0.427 | 0.834 | -0.495 | 0.072 | -0.119 | 0.072 | -0.025 | -0.079 | 0.098 | 0.047 | 0.107 | 0.044 | -0.063 | 0.047 | 20.174 | PROMISING (not significant after correction) |
| E5_score4 | X2_target2R | 337 | 0.433 | 1.505 | -1.031 | 0.067 | -1.017 | 0.067 | -0.078 | -0.155 | 0.073 | 0.063 | 0.144 | -0.009 | -0.038 | 0.086 | 27.736 | REJECT |
| E3_stage2_transition | X7_stage_drop | 190 | 0.326 | 1.305 | -0.537 | 0.064 | -0.267 | 0.057 | -0.107 | -0.210 | 0.124 | 0.006 | 0.125 | 0.003 | -0.042 | 0.158 | 19.689 | REJECT |
| E3_stage2_transition | X2_target2R | 163 | 0.423 | 1.483 | -0.991 | 0.056 | -1.016 | 0.056 | -0.136 | -0.227 | 0.146 | -0.030 | 0.105 | 0.004 | -0.038 | 0.151 | 29.595 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 190 | 0.305 | 1.121 | -0.418 | 0.052 | -0.208 | 0.045 | -0.104 | -0.183 | 0.143 | -0.037 | 0.189 | -0.085 | -0.038 | 0.173 | 15.100 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 233 | 0.416 | 0.878 | -0.546 | 0.047 | -0.149 | 0.047 | -0.071 | -0.131 | 0.115 | -0.015 | 0.076 | 0.023 | -0.077 | 0.130 | 18.369 | REJECT |
| E4_anchor_reclaim | X1_time10 | 242 | 0.566 | 0.561 | -0.653 | 0.034 | 0.139 | 0.034 | -0.064 | -0.110 | 0.036 | 0.033 | 0.010 | 0.054 | -0.068 | 0.066 | 9.174 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 190 | 0.332 | 0.897 | -0.424 | 0.014 | -0.205 | 0.014 | -0.102 | -0.165 | 0.093 | -0.064 | 0.088 | -0.061 | -0.063 | 0.061 | 15.011 | REJECT |
| E5_score4 | X7_stage_drop | 390 | 0.321 | 1.340 | -0.642 | -0.007 | -0.341 | -0.007 | -0.123 | -0.194 | 0.094 | -0.079 | 0.020 | -0.032 | -0.042 | 0.090 | 21.572 | REJECT |
| E5_score4 | X4_trendline_trail | 401 | 0.322 | 1.221 | -0.594 | -0.010 | -0.333 | -0.010 | -0.127 | -0.178 | 0.064 | -0.063 | 0.042 | -0.056 | -0.038 | 0.096 | 19.202 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 181 | 0.381 | 1.062 | -0.671 | -0.010 | -0.241 | -0.010 | -0.163 | -0.247 | 0.067 | -0.081 | 0.048 | -0.068 | -0.077 | 0.162 | 17.895 | REJECT |
| E5_score4 | X6_partial1R_then_line | 407 | 0.418 | 0.823 | -0.610 | -0.011 | -0.251 | -0.011 | -0.093 | -0.141 | 0.071 | -0.070 | 0.044 | -0.061 | -0.063 | 0.021 | 18.216 | REJECT |
| E5_score4 | X3_target3R | 326 | 0.374 | 1.659 | -1.027 | -0.022 | -1.027 | -0.022 | -0.180 | -0.262 | 0.011 | -0.047 | 0.046 | -0.089 | -0.009 | 0.139 | 31.917 | REJECT |
| E3_stage2_transition | X1_time10 | 183 | 0.519 | 0.570 | -0.687 | -0.035 | 0.042 | -0.035 | -0.151 | -0.209 | -0.004 | -0.064 | 0.008 | -0.078 | -0.068 | 0.099 | 8.880 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 86 | 0.372 | 1.841 | -1.160 | -0.044 | -1.056 | -0.044 | -0.351 | -0.512 | -0.183 | 0.061 | 0.124 | -0.143 | -0.038 | 0.225 | 9.849 | REJECT |
| E5_score4 | X1_time10 | 453 | 0.517 | 0.621 | -0.770 | -0.051 | 0.025 | -0.051 | -0.131 | -0.180 | 0.032 | -0.110 | 0.033 | -0.129 | -0.068 | 0.035 | 8.740 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 87 | 0.425 | 0.482 | -0.511 | -0.089 | -0.071 | -0.089 | -0.231 | -0.330 | -0.043 | -0.123 | -0.047 | -0.113 | -0.038 | 0.273 | 2.425 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 87 | 0.425 | 0.476 | -0.511 | -0.092 | -0.071 | -0.092 | -0.231 | -0.332 | -0.050 | -0.122 | -0.050 | -0.116 | -0.063 | 0.135 | 2.425 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 178 | 0.461 | 0.270 | -0.401 | -0.092 | -0.037 | -0.092 | -0.171 | -0.227 | -0.103 | -0.082 | -0.152 | -0.039 | -0.063 | 0.058 | 2.056 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 178 | 0.461 | 0.263 | -0.401 | -0.095 | -0.037 | -0.095 | -0.174 | -0.232 | -0.105 | -0.085 | -0.158 | -0.039 | -0.038 | 0.185 | 2.056 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 178 | 0.461 | 0.262 | -0.401 | -0.096 | -0.037 | -0.096 | -0.175 | -0.232 | -0.107 | -0.085 | -0.160 | -0.039 | -0.042 | 0.174 | 2.073 | REJECT |
| E5_score4 | X5_chandelier3atr | 417 | 0.331 | 1.038 | -0.665 | -0.101 | -0.348 | -0.101 | -0.202 | -0.243 | 0.022 | -0.189 | -0.065 | -0.134 | -0.077 | 0.078 | 16.319 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 87 | 0.425 | 0.460 | -0.519 | -0.102 | -0.071 | -0.102 | -0.243 | -0.334 | -0.065 | -0.130 | -0.047 | -0.135 | -0.042 | 0.267 | 2.471 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 974 | 0.145 | -0.009 | 0.154 |
| X2_target2R | 989 | 0.101 | -0.038 | 0.138 |
| X5_chandelier3atr | 1,125 | 0.068 | -0.077 | 0.145 |
| X1_time10 | 1,174 | 0.045 | -0.068 | 0.112 |
| X7_stage_drop | 1,130 | 0.006 | -0.042 | 0.048 |
| X4_trendline_trail | 1,154 | 0.005 | -0.038 | 0.043 |
| X6_partial1R_then_line | 1,160 | -0.002 | -0.063 | 0.061 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.005 | 0.069 | -0.106 | 0.649 | 121,543 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.010 | 0.133 | -0.203 | 0.656 | 144,168 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.020 | 0.245 | -0.371 | 0.660 | 189,758 |
| E1b_trigger_counter_trend | X3_target3R | 0.005 | 0.066 | -0.114 | 0.584 | 120,707 |
| E1b_trigger_counter_trend | X3_target3R | 0.010 | 0.126 | -0.217 | 0.580 | 141,565 |
| E1b_trigger_counter_trend | X3_target3R | 0.020 | 0.221 | -0.397 | 0.558 | 179,591 |
| E2_exhaustion_confluence | X5_chandelier3atr | 0.005 | 0.035 | -0.065 | 0.533 | 110,677 |
| E2_exhaustion_confluence | X5_chandelier3atr | 0.010 | 0.066 | -0.127 | 0.521 | 120,926 |
| E2_exhaustion_confluence | X5_chandelier3atr | 0.020 | 0.118 | -0.240 | 0.493 | 139,373 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 18 | 0.196 | 27 | 0.048 | 0.148 | -0.303 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 15 | 0.355 | 27 | 0.071 | 0.284 | -0.921 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 41 | -0.246 | 137 | -0.049 | -0.197 | -0.594 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 35 | 0.540 | 130 | 0.434 | 0.106 | -1.143 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.287 | 58 | 0.010 | -0.298 | -0.659 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.234 | 58 | 0.584 | -0.817 | -2.213 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 118 | -0.033 | 72 | 0.192 | -0.225 | -0.933 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 112 | -0.063 | 69 | 0.076 | -0.140 | -0.677 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 173 | -0.023 | 80 | 0.294 | -0.317 | -0.818 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 158 | -0.052 | 75 | 0.254 | -0.306 | -0.699 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 287 | -0.125 | 114 | 0.281 | -0.406 | -0.892 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 302 | -0.147 | 115 | 0.020 | -0.167 | -0.528 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1b_trigger_counter_trend + X5_chandelier3atr)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.100 | -0.156 | 0.644 | 132,276 |
| Max 1 open per sector | 0.100 | -0.156 | 0.644 | 132,276 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 220 | 75.593 | 0.243 | 0.468 | 13 | 0.064 | -0.075 | 0.853 | 119,879 |
| 0.75% | 220 | 75.593 | 0.243 | 0.468 | 13 | 0.095 | -0.111 | 0.857 | 130,398 |
| 1.00% | 220 | 75.593 | 0.243 | 0.468 | 13 | 0.126 | -0.146 | 0.861 | 141,248 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.