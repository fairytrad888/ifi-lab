# IFI Lab results: h4 · etfs
_Run 2026-12-13 04:04 UTC · 16 symbols · 2023-11-10 to 2026-12-11 · split 2025-05-26 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 -0.037R, X2_target2R -0.007R, X3_target3R +0.026R, X4_trendline_trail -0.015R, X5_chandelier3atr -0.003R, X6_partial1R_then_line -0.058R, X7_stage_drop -0.007R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 161 | 0.429 | 2.175 | -0.882 | 0.428 | -0.352 | 0.420 | 0.109 | -0.065 | 0.487 | 0.368 | 0.203 | 0.635 | -0.003 | 0.256 | 19.161 | PROMISING (not significant after correction) |
| E1b_trigger_counter_trend | X3_target3R | 158 | 0.418 | 2.481 | -1.099 | 0.396 | -1.032 | 0.396 | 0.105 | -0.082 | 0.574 | 0.223 | 0.262 | 0.518 | 0.026 | 0.249 | 23.013 | PROMISING (not significant after correction) |
| E1_trigger_with_trend | X3_target3R | 40 | 0.425 | 2.190 | -1.098 | 0.299 | -1.031 | 0.299 | -0.234 | -0.501 | 0.452 | 0.174 | 0.267 | 0.334 | 0.026 | 0.451 | 23.975 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X2_target2R | 41 | 0.488 | 1.692 | -1.140 | 0.241 | -1.016 | 0.241 | -0.199 | -0.489 | 0.483 | 0.032 | 0.205 | 0.279 | -0.007 | 0.383 | 18.707 | INCONCLUSIVE (too few trades) |
| E1b_trigger_counter_trend | X1_time10 | 163 | 0.540 | 1.179 | -0.926 | 0.211 | 0.141 | 0.211 | -0.005 | -0.098 | 0.382 | 0.032 | 0.089 | 0.325 | -0.037 | 0.141 | 8.166 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X3_target3R | 199 | 0.457 | 1.573 | -0.945 | 0.207 | -0.226 | 0.207 | 0.013 | -0.127 | 0.196 | 0.216 | 0.240 | 0.178 | 0.026 | 0.232 | 40.985 | REJECT |
| E1_trigger_with_trend | X1_time10 | 41 | 0.585 | 1.082 | -1.037 | 0.203 | 0.561 | 0.203 | -0.156 | -0.334 | 0.488 | -0.042 | 0.278 | 0.125 | -0.037 | 0.332 | 8.463 | INCONCLUSIVE (too few trades) |
| E1_trigger_with_trend | X5_chandelier3atr | 41 | 0.512 | 1.305 | -0.972 | 0.194 | 0.103 | 0.194 | -0.200 | -0.441 | 0.442 | -0.021 | 0.135 | 0.255 | -0.003 | 0.579 | 17.463 | INCONCLUSIVE (too few trades) |
| E4_anchor_reclaim | X2_target2R | 200 | 0.470 | 1.445 | -0.939 | 0.181 | -0.154 | 0.181 | 0.004 | -0.135 | 0.160 | 0.200 | 0.194 | 0.170 | -0.007 | 0.176 | 36.630 | PROMISING (not significant after correction) |
| E2_exhaustion_confluence | X1_time10 | 80 | 0.388 | 2.026 | -1.062 | 0.135 | -1.044 | 0.135 | -0.272 | -0.510 | 0.223 | 0.059 | 0.558 | -0.119 | -0.037 | 0.214 | 6.725 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 44 | 0.614 | 0.391 | -0.307 | 0.122 | 0.132 | 0.122 | -0.009 | -0.089 | 0.203 | 0.047 | 0.116 | 0.128 | -0.058 | 0.213 | 3.841 | INCONCLUSIVE (too few trades) |
| E1b_trigger_counter_trend | X2_target2R | 158 | 0.418 | 1.821 | -1.099 | 0.120 | -1.032 | 0.120 | -0.111 | -0.262 | 0.284 | -0.039 | -0.003 | 0.232 | -0.007 | 0.198 | 17.924 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 80 | 0.312 | 2.604 | -1.021 | 0.112 | -1.042 | 0.095 | -0.366 | -0.581 | 0.285 | -0.037 | 0.418 | -0.072 | -0.003 | 0.381 | 13.537 | REJECT |
| E1_trigger_with_trend | X4_trendline_trail | 44 | 0.591 | 0.398 | -0.326 | 0.102 | 0.117 | 0.102 | -0.039 | -0.135 | 0.176 | 0.034 | 0.119 | 0.084 | -0.015 | 0.440 | 3.864 | INCONCLUSIVE (too few trades) |
| E3_stage2_transition | X3_target3R | 161 | 0.404 | 1.703 | -0.985 | 0.100 | -1.019 | 0.100 | -0.126 | -0.315 | 0.183 | 0.020 | 0.173 | 0.025 | 0.026 | 0.256 | 33.168 | REJECT |
| E1_trigger_with_trend | X7_stage_drop | 44 | 0.591 | 0.391 | -0.326 | 0.098 | 0.117 | 0.098 | -0.043 | -0.135 | 0.176 | 0.026 | 0.119 | 0.075 | -0.007 | 0.490 | 3.886 | INCONCLUSIVE (too few trades) |
| E3_stage2_transition | X7_stage_drop | 190 | 0.332 | 1.282 | -0.532 | 0.069 | -0.254 | 0.063 | -0.102 | -0.225 | 0.124 | 0.016 | 0.142 | -0.001 | -0.007 | 0.265 | 19.784 | REJECT |
| E4_anchor_reclaim | X4_trendline_trail | 255 | 0.373 | 0.999 | -0.484 | 0.068 | -0.204 | 0.068 | -0.054 | -0.114 | 0.088 | 0.050 | 0.141 | 0.008 | -0.015 | 0.201 | 20.255 | REJECT |
| E4_anchor_reclaim | X7_stage_drop | 242 | 0.355 | 1.117 | -0.514 | 0.066 | -0.174 | 0.066 | -0.071 | -0.135 | 0.128 | 0.009 | 0.112 | 0.028 | -0.007 | 0.245 | 23.099 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 255 | 0.416 | 0.849 | -0.497 | 0.063 | -0.156 | 0.063 | -0.033 | -0.077 | 0.098 | 0.029 | 0.106 | 0.027 | -0.058 | 0.072 | 20.078 | REJECT |
| E5_score4 | X2_target2R | 336 | 0.432 | 1.511 | -1.039 | 0.062 | -1.017 | 0.062 | -0.084 | -0.202 | 0.030 | 0.085 | 0.136 | -0.012 | -0.007 | 0.129 | 27.688 | REJECT |
| E3_stage2_transition | X2_target2R | 164 | 0.421 | 1.493 | -0.988 | 0.056 | -1.016 | 0.056 | -0.146 | -0.271 | 0.146 | -0.031 | 0.124 | -0.016 | -0.007 | 0.195 | 29.366 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 190 | 0.305 | 1.102 | -0.417 | 0.047 | -0.208 | 0.040 | -0.111 | -0.189 | 0.143 | -0.048 | 0.186 | -0.090 | -0.015 | 0.231 | 15.068 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 234 | 0.415 | 0.878 | -0.553 | 0.040 | -0.145 | 0.040 | -0.076 | -0.160 | 0.115 | -0.027 | 0.079 | 0.009 | -0.003 | 0.196 | 18.282 | REJECT |
| E4_anchor_reclaim | X1_time10 | 242 | 0.570 | 0.551 | -0.650 | 0.035 | 0.126 | 0.035 | -0.055 | -0.101 | 0.036 | 0.034 | 0.007 | 0.058 | -0.037 | 0.118 | 9.198 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 190 | 0.332 | 0.882 | -0.424 | 0.009 | -0.205 | 0.009 | -0.105 | -0.171 | 0.093 | -0.073 | 0.086 | -0.066 | -0.058 | 0.087 | 14.979 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 80 | 0.300 | 2.679 | -1.149 | -0.001 | -1.062 | -0.001 | -0.408 | -0.597 | 0.015 | -0.014 | 0.171 | -0.104 | 0.026 | 0.340 | 12.912 | REJECT |
| E5_score4 | X6_partial1R_then_line | 404 | 0.418 | 0.825 | -0.614 | -0.012 | -0.243 | -0.012 | -0.090 | -0.143 | 0.075 | -0.072 | 0.034 | -0.053 | -0.058 | 0.045 | 18.389 | REJECT |
| E3_stage2_transition | X5_chandelier3atr | 181 | 0.381 | 1.061 | -0.674 | -0.013 | -0.241 | -0.013 | -0.155 | -0.220 | 0.067 | -0.087 | 0.055 | -0.080 | -0.003 | 0.249 | 17.983 | REJECT |
| E5_score4 | X7_stage_drop | 387 | 0.323 | 1.309 | -0.645 | -0.014 | -0.339 | -0.014 | -0.140 | -0.220 | 0.098 | -0.093 | -0.005 | -0.021 | -0.007 | 0.171 | 21.690 | REJECT |
| E5_score4 | X4_trendline_trail | 398 | 0.322 | 1.204 | -0.595 | -0.016 | -0.331 | -0.016 | -0.131 | -0.189 | 0.067 | -0.076 | 0.015 | -0.044 | -0.015 | 0.142 | 19.304 | REJECT |
| E5_score4 | X3_target3R | 326 | 0.374 | 1.630 | -1.027 | -0.033 | -1.027 | -0.033 | -0.185 | -0.262 | -0.006 | -0.053 | 0.028 | -0.093 | 0.026 | 0.187 | 31.844 | REJECT |
| E3_stage2_transition | X1_time10 | 183 | 0.519 | 0.564 | -0.686 | -0.037 | 0.042 | -0.037 | -0.152 | -0.211 | -0.004 | -0.068 | 0.015 | -0.089 | -0.037 | 0.131 | 8.891 | REJECT |
| E5_score4 | X1_time10 | 450 | 0.520 | 0.632 | -0.773 | -0.042 | 0.031 | -0.042 | -0.122 | -0.172 | 0.029 | -0.090 | 0.039 | -0.115 | -0.037 | 0.070 | 8.756 | REJECT |
| E5_score4 | X5_chandelier3atr | 414 | 0.338 | 1.032 | -0.669 | -0.093 | -0.345 | -0.093 | -0.192 | -0.268 | 0.025 | -0.175 | -0.060 | -0.123 | -0.003 | 0.158 | 16.413 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 174 | 0.448 | 0.259 | -0.402 | -0.106 | -0.044 | -0.106 | -0.185 | -0.259 | -0.103 | -0.109 | -0.163 | -0.053 | -0.058 | 0.091 | 2.057 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 174 | 0.448 | 0.253 | -0.402 | -0.109 | -0.044 | -0.109 | -0.189 | -0.263 | -0.105 | -0.113 | -0.169 | -0.053 | -0.015 | 0.243 | 2.057 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 174 | 0.448 | 0.251 | -0.402 | -0.110 | -0.044 | -0.110 | -0.189 | -0.266 | -0.107 | -0.113 | -0.171 | -0.053 | -0.007 | 0.284 | 2.075 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 80 | 0.400 | 0.445 | -0.505 | -0.125 | -0.089 | -0.125 | -0.267 | -0.325 | -0.043 | -0.196 | -0.080 | -0.152 | -0.015 | 0.345 | 2.475 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 80 | 0.400 | 0.438 | -0.505 | -0.128 | -0.089 | -0.128 | -0.267 | -0.326 | -0.050 | -0.195 | -0.083 | -0.155 | -0.058 | 0.161 | 2.475 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 80 | 0.400 | 0.420 | -0.513 | -0.140 | -0.089 | -0.140 | -0.277 | -0.334 | -0.065 | -0.204 | -0.080 | -0.176 | -0.007 | 0.389 | 2.525 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 80 | 0.325 | 1.918 | -1.148 | -0.151 | -1.060 | -0.151 | -0.479 | -0.640 | -0.183 | -0.125 | 0.023 | -0.256 | -0.007 | 0.290 | 9.850 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 964 | 0.126 | 0.026 | 0.100 |
| X2_target2R | 979 | 0.085 | -0.007 | 0.091 |
| X5_chandelier3atr | 1,111 | 0.049 | -0.003 | 0.052 |
| X1_time10 | 1,159 | 0.031 | -0.037 | 0.068 |
| X7_stage_drop | 1,117 | -0.002 | -0.007 | 0.005 |
| X4_trendline_trail | 1,141 | -0.004 | -0.015 | 0.011 |
| X6_partial1R_then_line | 1,147 | -0.009 | -0.058 | 0.049 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.005 | 0.076 | -0.103 | 0.737 | 123,585 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.010 | 0.147 | -0.197 | 0.743 | 148,524 |
| E1b_trigger_counter_trend | X5_chandelier3atr | 0.020 | 0.269 | -0.361 | 0.745 | 199,062 |
| E1b_trigger_counter_trend | X3_target3R | 0.005 | 0.056 | -0.114 | 0.490 | 116,993 |
| E1b_trigger_counter_trend | X3_target3R | 0.010 | 0.104 | -0.217 | 0.479 | 133,182 |
| E1b_trigger_counter_trend | X3_target3R | 0.020 | 0.176 | -0.397 | 0.442 | 159,737 |
| E1b_trigger_counter_trend | X1_time10 | 0.005 | 0.027 | -0.111 | 0.247 | 108,062 |
| E1b_trigger_counter_trend | X1_time10 | 0.010 | 0.050 | -0.214 | 0.235 | 115,152 |
| E1b_trigger_counter_trend | X1_time10 | 0.020 | 0.083 | -0.399 | 0.207 | 125,561 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 18 | 0.196 | 26 | 0.037 | 0.159 | -0.285 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 15 | 0.355 | 26 | 0.101 | 0.254 | -0.962 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 41 | -0.250 | 133 | -0.065 | -0.185 | -0.590 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 35 | 0.538 | 126 | 0.398 | 0.140 | -1.059 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 29 | -0.282 | 51 | -0.036 | -0.247 | -0.634 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 29 | -0.234 | 51 | 0.308 | -0.542 | -1.956 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 120 | -0.036 | 70 | 0.189 | -0.225 | -0.956 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 114 | -0.066 | 67 | 0.077 | -0.143 | -0.748 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 175 | -0.030 | 80 | 0.283 | -0.314 | -0.840 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 159 | -0.058 | 75 | 0.248 | -0.305 | -0.741 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 287 | -0.125 | 111 | 0.266 | -0.392 | -0.854 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 302 | -0.141 | 112 | 0.034 | -0.175 | -0.547 | NO CLEAR EFFECT |

## P4 · Portfolio heat (E1b_trigger_counter_trend + X5_chandelier3atr)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.110 | -0.151 | 0.725 | 135,131 |
| Max 1 open per sector | 0.110 | -0.151 | 0.725 | 135,131 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 219 | 76.108 | 0.242 | 0.457 | 13 | 0.072 | -0.075 | 0.950 | 122,029 |
| 0.75% | 219 | 76.108 | 0.242 | 0.457 | 13 | 0.107 | -0.111 | 0.959 | 133,908 |
| 1.00% | 219 | 76.108 | 0.242 | 0.457 | 13 | 0.141 | -0.146 | 0.967 | 146,321 |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.