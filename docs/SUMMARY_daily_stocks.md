# IFI Lab results: daily · stocks
_Run 2026-12-26 17:30 UTC · 61 symbols · 2000-01-03 to 2026-12-24 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

> **Survivorship bias:** this stock list was chosen in 2026 from today's large caps, so random long entries earn money too. Judge stock setups by their edge over the random-entry control, not by raw expectancy.

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.042R, X2_target2R +0.109R, X3_target3R +0.176R, X4_trendline_trail +0.060R, X5_chandelier3atr +0.146R, X6_partial1R_then_line +0.008R, X7_stage_drop +0.078R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 527 | 0.412 | 2.275 | -1.042 | 0.323 | -1.018 | 0.323 | 0.172 | 0.105 | 0.278 | 0.374 | 0.356 | 0.291 | 0.176 | 0.298 | 26.683 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 529 | 0.435 | 1.666 | -0.778 | 0.284 | -0.259 | 0.270 | 0.142 | 0.064 | 0.210 | 0.366 | 0.381 | 0.187 | 0.146 | 0.301 | 19.947 | REJECT |
| E4_anchor_reclaim | X3_target3R | 3190 | 0.473 | 1.649 | -0.959 | 0.275 | -0.201 | 0.275 | 0.223 | 0.195 | 0.244 | 0.308 | 0.305 | 0.245 | 0.176 | 0.228 | 38.918 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 528 | 0.455 | 1.797 | -1.047 | 0.245 | -1.010 | 0.245 | 0.122 | 0.021 | 0.236 | 0.256 | 0.251 | 0.239 | 0.109 | 0.212 | 21.430 | ADOPT |
| E4_anchor_reclaim | X2_target2R | 3194 | 0.491 | 1.450 | -0.961 | 0.222 | -0.054 | 0.222 | 0.177 | 0.145 | 0.201 | 0.243 | 0.244 | 0.199 | 0.109 | 0.150 | 34.511 | ADOPT |
| E1b_trigger_counter_trend | X3_target3R | 2535 | 0.390 | 2.169 | -1.048 | 0.207 | -1.016 | 0.207 | 0.142 | 0.077 | 0.141 | 0.293 | 0.212 | 0.202 | 0.176 | 0.234 | 25.912 | REJECT |
| E5_score4 | X3_target3R | 5329 | 0.418 | 1.913 | -1.025 | 0.203 | -1.015 | 0.203 | 0.160 | 0.141 | 0.184 | 0.224 | 0.209 | 0.198 | 0.176 | 0.216 | 32.451 | REJECT |
| E3_stage2_transition | X3_target3R | 2523 | 0.413 | 1.885 | -1.001 | 0.192 | -1.013 | 0.192 | 0.130 | 0.092 | 0.198 | 0.185 | 0.159 | 0.224 | 0.176 | 0.233 | 34.103 | REJECT |
| E5_score4 | X2_target2R | 5633 | 0.452 | 1.606 | -1.023 | 0.165 | -1.009 | 0.165 | 0.127 | 0.110 | 0.146 | 0.185 | 0.172 | 0.158 | 0.109 | 0.142 | 27.846 | ADOPT |
| E3_stage2_transition | X2_target2R | 2555 | 0.446 | 1.614 | -1.005 | 0.164 | -1.008 | 0.164 | 0.111 | 0.085 | 0.171 | 0.157 | 0.142 | 0.186 | 0.109 | 0.158 | 28.770 | ADOPT |
| E1_trigger_with_trend | X1_time10 | 531 | 0.540 | 0.959 | -0.776 | 0.162 | 0.120 | 0.162 | 0.069 | 0.007 | 0.150 | 0.174 | 0.166 | 0.157 | 0.042 | 0.138 | 8.620 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 3933 | 0.366 | 1.362 | -0.552 | 0.149 | -0.255 | 0.147 | 0.108 | 0.085 | 0.128 | 0.171 | 0.164 | 0.134 | 0.078 | 0.124 | 23.571 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 2623 | 0.382 | 1.724 | -0.825 | 0.149 | -0.440 | 0.146 | 0.083 | 0.045 | 0.046 | 0.285 | 0.163 | 0.136 | 0.146 | 0.211 | 19.504 | REJECT |
| E5_score4 | X7_stage_drop | 6435 | 0.353 | 1.581 | -0.646 | 0.140 | -0.305 | 0.131 | 0.100 | 0.077 | 0.132 | 0.150 | 0.133 | 0.148 | 0.078 | 0.113 | 22.565 | ADOPT |
| E3_stage2_transition | X5_chandelier3atr | 2877 | 0.393 | 1.375 | -0.666 | 0.137 | -0.280 | 0.131 | 0.085 | 0.058 | 0.130 | 0.145 | 0.099 | 0.175 | 0.146 | 0.208 | 20.584 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 2541 | 0.427 | 1.728 | -1.049 | 0.135 | -1.012 | 0.135 | 0.078 | 0.038 | 0.070 | 0.220 | 0.152 | 0.120 | 0.109 | 0.157 | 20.953 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 3598 | 0.420 | 1.127 | -0.596 | 0.127 | -0.197 | 0.125 | 0.088 | 0.070 | 0.088 | 0.166 | 0.145 | 0.108 | 0.146 | 0.201 | 21.589 | REJECT |
| E5_score4 | X4_trendline_trail | 6783 | 0.338 | 1.480 | -0.569 | 0.124 | -0.285 | 0.115 | 0.090 | 0.072 | 0.107 | 0.142 | 0.127 | 0.121 | 0.060 | 0.094 | 19.862 | ADOPT |
| E4_anchor_reclaim | X4_trendline_trail | 4307 | 0.336 | 1.278 | -0.474 | 0.114 | -0.252 | 0.112 | 0.078 | 0.057 | 0.087 | 0.141 | 0.123 | 0.105 | 0.060 | 0.100 | 19.714 | ADOPT |
| E5_score4 | X5_chandelier3atr | 6570 | 0.390 | 1.363 | -0.689 | 0.110 | -0.286 | 0.106 | 0.076 | 0.055 | 0.104 | 0.117 | 0.095 | 0.127 | 0.146 | 0.187 | 19.493 | REJECT |
| E3_stage2_transition | X7_stage_drop | 3145 | 0.319 | 1.434 | -0.515 | 0.107 | -0.283 | 0.103 | 0.057 | 0.028 | 0.110 | 0.105 | 0.064 | 0.151 | 0.078 | 0.127 | 18.245 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 1268 | 0.325 | 2.601 | -1.094 | 0.106 | -1.034 | 0.106 | 0.006 | -0.037 | 0.051 | 0.168 | 0.145 | 0.070 | 0.176 | 0.257 | 15.488 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 1285 | 0.318 | 2.392 | -0.974 | 0.095 | -1.012 | 0.076 | -0.023 | -0.086 | 0.024 | 0.174 | 0.149 | 0.044 | 0.146 | 0.242 | 15.619 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 3150 | 0.288 | 1.278 | -0.387 | 0.093 | -0.223 | 0.088 | 0.050 | 0.026 | 0.081 | 0.106 | 0.066 | 0.119 | 0.060 | 0.106 | 13.725 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 4313 | 0.384 | 0.951 | -0.477 | 0.071 | -0.217 | 0.071 | 0.045 | 0.028 | 0.048 | 0.094 | 0.078 | 0.064 | 0.008 | 0.034 | 19.326 | ADOPT |
| E1_trigger_with_trend | X7_stage_drop | 559 | 0.445 | 0.484 | -0.266 | 0.068 | -0.046 | 0.066 | 0.005 | -0.022 | 0.022 | 0.120 | 0.039 | 0.098 | 0.078 | 0.210 | 3.669 | REJECT |
| E5_score4 | X6_partial1R_then_line | 6874 | 0.412 | 0.975 | -0.575 | 0.063 | -0.210 | 0.063 | 0.039 | 0.026 | 0.048 | 0.080 | 0.067 | 0.060 | 0.008 | 0.027 | 19.051 | ADOPT |
| E1_trigger_with_trend | X4_trendline_trail | 559 | 0.447 | 0.462 | -0.262 | 0.062 | -0.043 | 0.059 | 0.000 | -0.028 | 0.005 | 0.125 | 0.040 | 0.084 | 0.060 | 0.177 | 3.231 | REJECT |
| E3_stage2_transition | X1_time10 | 3029 | 0.507 | 0.716 | -0.645 | 0.045 | 0.011 | 0.045 | 0.013 | -0.006 | 0.044 | 0.047 | 0.036 | 0.055 | 0.042 | 0.084 | 9.116 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 3150 | 0.329 | 0.924 | -0.387 | 0.044 | -0.203 | 0.044 | 0.016 | -0.002 | 0.035 | 0.054 | 0.028 | 0.060 | 0.008 | 0.039 | 13.464 | PROMISING (not significant after correction) |
| E2_exhaustion_confluence | X2_target2R | 1273 | 0.381 | 1.896 | -1.098 | 0.043 | -1.028 | 0.043 | -0.041 | -0.092 | -0.007 | 0.098 | 0.054 | 0.032 | 0.109 | 0.179 | 11.545 | REJECT |
| E4_anchor_reclaim | X1_time10 | 3996 | 0.523 | 0.631 | -0.603 | 0.043 | 0.038 | 0.043 | 0.018 | 0.005 | 0.016 | 0.069 | 0.047 | 0.038 | 0.042 | 0.077 | 9.304 | REJECT |
| E5_score4 | X1_time10 | 7631 | 0.501 | 0.770 | -0.697 | 0.038 | 0.002 | 0.038 | 0.016 | 0.002 | 0.024 | 0.053 | 0.042 | 0.033 | 0.042 | 0.067 | 8.940 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 559 | 0.449 | 0.404 | -0.262 | 0.037 | -0.040 | 0.037 | -0.011 | -0.036 | -0.006 | 0.084 | 0.001 | 0.074 | 0.008 | 0.076 | 3.229 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 2636 | 0.482 | 0.961 | -0.823 | 0.037 | -0.049 | 0.037 | -0.007 | -0.033 | 0.007 | 0.076 | 0.041 | 0.032 | 0.042 | 0.085 | 8.337 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 2822 | 0.454 | 0.353 | -0.320 | -0.015 | -0.036 | -0.015 | -0.033 | -0.045 | -0.016 | -0.013 | -0.002 | -0.026 | 0.078 | 0.129 | 2.233 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 2822 | 0.456 | 0.348 | -0.319 | -0.015 | -0.034 | -0.015 | -0.034 | -0.048 | -0.019 | -0.011 | -0.004 | -0.026 | 0.060 | 0.111 | 2.147 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 2822 | 0.459 | 0.339 | -0.319 | -0.017 | -0.031 | -0.017 | -0.035 | -0.048 | -0.019 | -0.015 | -0.008 | -0.026 | 0.008 | 0.040 | 2.146 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 1291 | 0.456 | 0.487 | -0.461 | -0.029 | -0.039 | -0.029 | -0.067 | -0.096 | -0.021 | -0.037 | -0.037 | -0.021 | 0.078 | 0.157 | 2.204 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 1291 | 0.455 | 0.473 | -0.461 | -0.035 | -0.039 | -0.035 | -0.072 | -0.096 | -0.034 | -0.037 | -0.040 | -0.032 | 0.060 | 0.135 | 2.098 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 1291 | 0.461 | 0.455 | -0.457 | -0.037 | -0.033 | -0.037 | -0.069 | -0.096 | -0.036 | -0.037 | -0.041 | -0.033 | 0.008 | 0.054 | 2.094 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 1285 | 0.395 | 1.386 | -0.969 | -0.040 | -0.718 | -0.042 | -0.119 | -0.168 | -0.041 | -0.038 | -0.003 | -0.075 | 0.042 | 0.110 | 7.114 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 15,372 | 0.213 | 0.176 | 0.037 |
| X2_target2R | 15,724 | 0.164 | 0.109 | 0.055 |
| X5_chandelier3atr | 17,482 | 0.128 | 0.146 | -0.018 |
| X7_stage_drop | 18,185 | 0.098 | 0.078 | 0.020 |
| X4_trendline_trail | 18,912 | 0.083 | 0.060 | 0.023 |
| X6_partial1R_then_line | 19,009 | 0.042 | 0.008 | 0.035 |
| X1_time10 | 19,108 | 0.038 | 0.042 | -0.004 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.020 | -0.100 | 0.197 | 168,494 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.037 | -0.191 | 0.196 | 267,799 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.067 | -0.349 | 0.193 | 574,769 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.005 | 0.021 | -0.078 | 0.271 | 174,874 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.010 | 0.040 | -0.151 | 0.266 | 287,995 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.020 | 0.073 | -0.284 | 0.258 | 667,363 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.032 | -0.091 | 0.348 | 232,382 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.062 | -0.176 | 0.349 | 500,692 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.115 | -0.328 | 0.351 | 1,889,844 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 236 | 0.056 | 323 | 0.066 | -0.010 | -0.205 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 225 | 0.072 | 304 | 0.441 | -0.369 | -0.804 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 747 | 0.004 | 2075 | -0.022 | 0.026 | -0.032 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 695 | 0.202 | 1928 | 0.130 | 0.072 | -0.130 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 314 | -0.086 | 977 | -0.019 | -0.067 | -0.185 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 311 | -0.009 | 974 | 0.128 | -0.137 | -0.509 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 1875 | 0.089 | 1275 | 0.098 | -0.008 | -0.144 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 1714 | 0.156 | 1163 | 0.109 | 0.048 | -0.100 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 2610 | 0.125 | 1697 | 0.098 | 0.027 | -0.079 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 2222 | 0.136 | 1376 | 0.112 | 0.023 | -0.086 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 4456 | 0.142 | 2327 | 0.090 | 0.052 | -0.053 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 4416 | 0.124 | 2154 | 0.081 | 0.043 | -0.066 | NO CLEAR EFFECT |

## P3 · Earnings drift (stocks)

| test | n | mean | mean_vs_spy | hit_vs_spy | ci_low |
|---|---|---|---|---|---|
| Positive earnings gap → hold 20 bars | 758 | 0.016 | 0.009 | 0.532 |  |
| IFI setups ≤20 bars after positive gap (R, X4) | 808 | 0.165 |  |  | 0.082 |
| Same setups at other times (R, X4) | 18104 | 0.079 |  |  | 0.062 |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.028 | -0.146 | 0.193 | 211,667 |
| Max 1 open per sector | 0.033 | -0.127 | 0.261 | 239,316 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 1282 | 47.562 | 0.271 | 0.461 | 14 | 0.045 | -0.091 | 0.496 | 327,547 |
| 0.75% | 1282 | 47.562 | 0.271 | 0.461 | 14 | 0.067 | -0.133 | 0.503 | 574,796 |
| 1.00% | 1282 | 47.562 | 0.271 | 0.461 | 14 | 0.089 | -0.174 | 0.509 | 989,194 |

## E6 · Playbook E4 after a positive earnings gap (stocks)

| group | n | expectancy | ci_low | verdict |
|---|---|---|---|---|
| E4 ≤20 bars after positive gap | 201 | 0.423 |  |  |
| E4 at other times | 2989 | 0.266 |  |  |
| Difference (95% CI low) | 3190 | 0.157 | -0.021 | NO CLEAR EFFECT |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.