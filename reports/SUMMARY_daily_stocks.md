# IFI Lab results: daily · stocks
_Run 2026-12-13 04:03 UTC · 61 symbols · 2000-01-03 to 2026-12-11 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

> **Survivorship bias:** this stock list was chosen in 2026 from today's large caps, so random long entries earn money too. Judge stock setups by their edge over the random-entry control, not by raw expectancy.

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.040R, X2_target2R +0.104R, X3_target3R +0.156R, X4_trendline_trail +0.047R, X5_chandelier3atr +0.126R, X6_partial1R_then_line -0.003R, X7_stage_drop +0.067R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 524 | 0.408 | 2.301 | -1.042 | 0.323 | -1.019 | 0.323 | 0.176 | 0.096 | 0.278 | 0.373 | 0.355 | 0.291 | 0.156 | 0.274 | 26.817 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 526 | 0.432 | 1.683 | -0.778 | 0.284 | -0.265 | 0.269 | 0.141 | 0.032 | 0.210 | 0.366 | 0.380 | 0.186 | 0.126 | 0.278 | 20.042 | ADOPT |
| E4_anchor_reclaim | X3_target3R | 3183 | 0.472 | 1.654 | -0.960 | 0.274 | -0.215 | 0.274 | 0.222 | 0.186 | 0.244 | 0.306 | 0.304 | 0.244 | 0.156 | 0.209 | 38.949 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 525 | 0.451 | 1.815 | -1.047 | 0.245 | -1.012 | 0.245 | 0.120 | 0.064 | 0.236 | 0.255 | 0.250 | 0.239 | 0.104 | 0.208 | 21.533 | ADOPT |
| E4_anchor_reclaim | X2_target2R | 3187 | 0.489 | 1.455 | -0.962 | 0.221 | -0.067 | 0.221 | 0.176 | 0.146 | 0.201 | 0.241 | 0.244 | 0.198 | 0.104 | 0.148 | 34.541 | ADOPT |
| E1b_trigger_counter_trend | X3_target3R | 2524 | 0.387 | 2.185 | -1.048 | 0.204 | -1.017 | 0.204 | 0.139 | 0.096 | 0.141 | 0.288 | 0.210 | 0.199 | 0.156 | 0.215 | 25.981 | REJECT |
| E5_score4 | X3_target3R | 5322 | 0.417 | 1.916 | -1.025 | 0.202 | -1.015 | 0.202 | 0.160 | 0.132 | 0.184 | 0.221 | 0.207 | 0.197 | 0.156 | 0.194 | 32.457 | ADOPT |
| E3_stage2_transition | X3_target3R | 2518 | 0.411 | 1.892 | -1.001 | 0.190 | -1.013 | 0.190 | 0.129 | 0.085 | 0.198 | 0.180 | 0.157 | 0.222 | 0.156 | 0.215 | 34.134 | REJECT |
| E5_score4 | X2_target2R | 5626 | 0.451 | 1.608 | -1.023 | 0.164 | -1.009 | 0.164 | 0.128 | 0.113 | 0.146 | 0.182 | 0.170 | 0.157 | 0.104 | 0.136 | 27.847 | ADOPT |
| E3_stage2_transition | X2_target2R | 2550 | 0.444 | 1.620 | -1.004 | 0.162 | -1.008 | 0.162 | 0.108 | 0.086 | 0.171 | 0.152 | 0.140 | 0.184 | 0.104 | 0.157 | 28.791 | ADOPT |
| E1_trigger_with_trend | X1_time10 | 528 | 0.538 | 0.965 | -0.776 | 0.160 | 0.114 | 0.160 | 0.066 | 0.023 | 0.150 | 0.171 | 0.165 | 0.156 | 0.040 | 0.145 | 8.650 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 3926 | 0.366 | 1.366 | -0.552 | 0.149 | -0.256 | 0.147 | 0.106 | 0.088 | 0.128 | 0.171 | 0.164 | 0.134 | 0.067 | 0.109 | 23.600 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 2611 | 0.380 | 1.736 | -0.825 | 0.147 | -0.445 | 0.143 | 0.084 | 0.044 | 0.046 | 0.282 | 0.163 | 0.132 | 0.126 | 0.194 | 19.556 | REJECT |
| E5_score4 | X7_stage_drop | 6427 | 0.353 | 1.583 | -0.646 | 0.140 | -0.305 | 0.131 | 0.102 | 0.077 | 0.132 | 0.149 | 0.132 | 0.148 | 0.067 | 0.100 | 22.579 | ADOPT |
| E3_stage2_transition | X5_chandelier3atr | 2870 | 0.392 | 1.380 | -0.666 | 0.136 | -0.284 | 0.130 | 0.083 | 0.042 | 0.130 | 0.142 | 0.097 | 0.175 | 0.126 | 0.188 | 20.608 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 2530 | 0.424 | 1.738 | -1.050 | 0.132 | -1.012 | 0.132 | 0.076 | 0.045 | 0.070 | 0.214 | 0.149 | 0.117 | 0.104 | 0.154 | 21.004 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 3591 | 0.419 | 1.130 | -0.597 | 0.127 | -0.197 | 0.125 | 0.089 | 0.063 | 0.088 | 0.166 | 0.145 | 0.108 | 0.126 | 0.187 | 21.619 | REJECT |
| E5_score4 | X4_trendline_trail | 6775 | 0.338 | 1.483 | -0.569 | 0.123 | -0.285 | 0.115 | 0.088 | 0.059 | 0.107 | 0.141 | 0.126 | 0.121 | 0.047 | 0.080 | 19.873 | ADOPT |
| E4_anchor_reclaim | X4_trendline_trail | 4300 | 0.335 | 1.281 | -0.474 | 0.114 | -0.253 | 0.112 | 0.079 | 0.053 | 0.087 | 0.141 | 0.123 | 0.105 | 0.047 | 0.087 | 19.735 | ADOPT |
| E5_score4 | X5_chandelier3atr | 6563 | 0.389 | 1.364 | -0.690 | 0.110 | -0.287 | 0.105 | 0.074 | 0.057 | 0.104 | 0.115 | 0.093 | 0.126 | 0.126 | 0.169 | 19.500 | REJECT |
| E3_stage2_transition | X7_stage_drop | 3135 | 0.318 | 1.441 | -0.515 | 0.107 | -0.284 | 0.102 | 0.058 | 0.031 | 0.110 | 0.104 | 0.063 | 0.151 | 0.067 | 0.115 | 18.281 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 1256 | 0.319 | 2.637 | -1.094 | 0.097 | -1.035 | 0.097 | -0.003 | -0.083 | 0.051 | 0.150 | 0.131 | 0.066 | 0.156 | 0.242 | 15.557 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 3140 | 0.286 | 1.285 | -0.387 | 0.092 | -0.224 | 0.087 | 0.049 | 0.030 | 0.081 | 0.104 | 0.065 | 0.119 | 0.047 | 0.094 | 13.747 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 1273 | 0.313 | 2.414 | -0.975 | 0.087 | -1.014 | 0.068 | -0.032 | -0.103 | 0.024 | 0.159 | 0.140 | 0.038 | 0.126 | 0.223 | 15.700 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 4306 | 0.383 | 0.953 | -0.477 | 0.071 | -0.218 | 0.071 | 0.046 | 0.028 | 0.048 | 0.094 | 0.078 | 0.064 | -0.003 | 0.021 | 19.346 | ADOPT |
| E1_trigger_with_trend | X7_stage_drop | 556 | 0.442 | 0.487 | -0.266 | 0.067 | -0.047 | 0.065 | 0.004 | -0.034 | 0.022 | 0.118 | 0.038 | 0.097 | 0.067 | 0.189 | 3.676 | REJECT |
| E5_score4 | X6_partial1R_then_line | 6866 | 0.411 | 0.975 | -0.575 | 0.063 | -0.212 | 0.062 | 0.039 | 0.028 | 0.048 | 0.079 | 0.066 | 0.060 | -0.003 | 0.016 | 19.060 | ADOPT |
| E1_trigger_with_trend | X4_trendline_trail | 556 | 0.444 | 0.465 | -0.262 | 0.061 | -0.045 | 0.058 | -0.002 | -0.034 | 0.005 | 0.124 | 0.039 | 0.084 | 0.047 | 0.165 | 3.237 | REJECT |
| E3_stage2_transition | X1_time10 | 3020 | 0.507 | 0.717 | -0.646 | 0.045 | 0.009 | 0.045 | 0.012 | -0.005 | 0.044 | 0.045 | 0.034 | 0.055 | 0.040 | 0.082 | 9.125 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 3140 | 0.327 | 0.928 | -0.388 | 0.043 | -0.204 | 0.043 | 0.015 | -0.003 | 0.035 | 0.053 | 0.027 | 0.059 | -0.003 | 0.028 | 13.485 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 3989 | 0.523 | 0.632 | -0.603 | 0.042 | 0.038 | 0.042 | 0.018 | 0.004 | 0.016 | 0.069 | 0.046 | 0.038 | 0.040 | 0.076 | 9.311 | REJECT |
| E5_score4 | X1_time10 | 7623 | 0.501 | 0.770 | -0.697 | 0.038 | 0.001 | 0.038 | 0.016 | 0.003 | 0.024 | 0.053 | 0.042 | 0.033 | 0.040 | 0.067 | 8.941 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 556 | 0.446 | 0.406 | -0.262 | 0.036 | -0.044 | 0.036 | -0.011 | -0.035 | -0.006 | 0.083 | -0.000 | 0.073 | -0.003 | 0.064 | 3.236 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 2624 | 0.480 | 0.963 | -0.824 | 0.034 | -0.057 | 0.034 | -0.009 | -0.032 | 0.007 | 0.071 | 0.040 | 0.029 | 0.040 | 0.083 | 8.352 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 1261 | 0.376 | 1.913 | -1.098 | 0.034 | -1.029 | 0.034 | -0.050 | -0.101 | -0.007 | 0.081 | 0.038 | 0.030 | 0.104 | 0.175 | 11.583 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 2810 | 0.452 | 0.354 | -0.320 | -0.015 | -0.037 | -0.015 | -0.034 | -0.043 | -0.016 | -0.015 | -0.003 | -0.026 | 0.067 | 0.117 | 2.234 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 2810 | 0.454 | 0.349 | -0.319 | -0.016 | -0.035 | -0.016 | -0.034 | -0.043 | -0.019 | -0.013 | -0.005 | -0.026 | 0.047 | 0.097 | 2.147 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 2810 | 0.457 | 0.340 | -0.319 | -0.018 | -0.033 | -0.018 | -0.035 | -0.044 | -0.019 | -0.016 | -0.009 | -0.026 | -0.003 | 0.027 | 2.147 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 1279 | 0.452 | 0.486 | -0.460 | -0.033 | -0.046 | -0.033 | -0.071 | -0.090 | -0.021 | -0.045 | -0.044 | -0.022 | 0.067 | 0.145 | 2.204 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 1279 | 0.451 | 0.472 | -0.460 | -0.039 | -0.046 | -0.039 | -0.075 | -0.097 | -0.034 | -0.045 | -0.047 | -0.032 | 0.047 | 0.121 | 2.098 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 1279 | 0.457 | 0.454 | -0.456 | -0.040 | -0.038 | -0.040 | -0.073 | -0.095 | -0.036 | -0.045 | -0.048 | -0.033 | -0.003 | 0.040 | 2.093 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 1273 | 0.390 | 1.391 | -0.970 | -0.048 | -0.756 | -0.050 | -0.125 | -0.174 | -0.041 | -0.056 | -0.017 | -0.077 | 0.040 | 0.102 | 7.134 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 15,327 | 0.211 | 0.156 | 0.055 |
| X2_target2R | 15,679 | 0.162 | 0.104 | 0.058 |
| X5_chandelier3atr | 17,434 | 0.127 | 0.126 | 0.000 |
| X7_stage_drop | 18,133 | 0.098 | 0.067 | 0.031 |
| X4_trendline_trail | 18,860 | 0.082 | 0.047 | 0.035 |
| X6_partial1R_then_line | 18,957 | 0.042 | -0.003 | 0.045 |
| X1_time10 | 19,057 | 0.037 | 0.040 | -0.003 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.021 | -0.100 | 0.206 | 172,737 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.039 | -0.191 | 0.206 | 280,885 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.071 | -0.349 | 0.203 | 627,666 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.005 | 0.019 | -0.080 | 0.235 | 165,039 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.010 | 0.036 | -0.157 | 0.228 | 257,312 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.020 | 0.065 | -0.298 | 0.217 | 538,795 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.029 | -0.119 | 0.242 | 214,740 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.056 | -0.225 | 0.247 | 429,069 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.103 | -0.404 | 0.256 | 1,405,411 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 236 | 0.056 | 320 | 0.064 | -0.008 | -0.206 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 225 | 0.072 | 301 | 0.442 | -0.369 | -0.781 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 747 | 0.004 | 2063 | -0.023 | 0.027 | -0.040 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 695 | 0.201 | 1916 | 0.127 | 0.074 | -0.151 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 314 | -0.086 | 965 | -0.024 | -0.062 | -0.180 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 311 | -0.010 | 962 | 0.119 | -0.129 | -0.523 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 1875 | 0.089 | 1265 | 0.096 | -0.007 | -0.135 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 1714 | 0.155 | 1156 | 0.107 | 0.047 | -0.106 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 2610 | 0.125 | 1690 | 0.097 | 0.027 | -0.082 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 2222 | 0.136 | 1369 | 0.112 | 0.024 | -0.088 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 4456 | 0.142 | 2319 | 0.088 | 0.053 | -0.050 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 4416 | 0.124 | 2147 | 0.079 | 0.045 | -0.065 | NO CLEAR EFFECT |

## P3 · Earnings drift (stocks)

| test | n | mean | mean_vs_spy | hit_vs_spy | ci_low |
|---|---|---|---|---|---|
| Positive earnings gap → hold 20 bars | 761 | 0.016 | 0.009 | 0.532 |  |
| IFI setups ≤20 bars after positive gap (R, X4) | 810 | 0.164 |  |  | 0.083 |
| Same setups at other times (R, X4) | 18050 | 0.079 |  |  | 0.061 |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.030 | -0.146 | 0.208 | 223,219 |
| Max 1 open per sector | 0.034 | -0.127 | 0.265 | 242,816 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 1270 | 47.179 | 0.280 | 0.462 | 15 | 0.043 | -0.076 | 0.573 | 314,410 |
| 0.75% | 1270 | 47.179 | 0.280 | 0.462 | 15 | 0.065 | -0.112 | 0.578 | 540,764 |
| 1.00% | 1270 | 47.179 | 0.280 | 0.462 | 15 | 0.086 | -0.147 | 0.583 | 912,282 |

## E6 · Playbook E4 after a positive earnings gap (stocks)

| group | n | expectancy | ci_low | verdict |
|---|---|---|---|---|
| E4 ≤20 bars after positive gap | 201 | 0.426 |  |  |
| E4 at other times | 2982 | 0.264 |  |  |
| Difference (95% CI low) | 3183 | 0.162 | -0.014 | NO CLEAR EFFECT |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.