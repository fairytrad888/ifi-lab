# IFI Lab results: daily · stocks
_Run 2027-01-02 18:01 UTC · 61 symbols · 2000-01-03 to 2026-12-31 · split 2015-01-01 · 42 setup×exit tests (Bonferroni-adjusted) · engine v1.3.3_

> **Survivorship bias:** this stock list was chosen in 2026 from today's large caps, so random long entries earn money too. Judge stock setups by their edge over the random-entry control, not by raw expectancy.

## P1 · Exits × setups (R per trade, after costs)

Random-entry control (same stops and exits), mean expectancy by exit: X1_time10 +0.037R, X2_target2R +0.109R, X3_target3R +0.168R, X4_trendline_trail +0.064R, X5_chandelier3atr +0.144R, X6_partial1R_then_line +0.011R, X7_stage_drop +0.083R

| setup | exit | n | win_rate | avg_win | avg_loss | expectancy | median | exp_w10 | ci_low | ci_low_adj | exp_early | exp_late | exp_symA | exp_symB | random_mean | random_p95 | avg_bars | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 527 | 0.412 | 2.278 | -1.042 | 0.325 | -1.018 | 0.325 | 0.174 | 0.106 | 0.278 | 0.376 | 0.358 | 0.292 | 0.168 | 0.295 | 26.706 | ADOPT |
| E1_trigger_with_trend | X5_chandelier3atr | 529 | 0.435 | 1.669 | -0.778 | 0.286 | -0.259 | 0.271 | 0.144 | 0.065 | 0.210 | 0.369 | 0.383 | 0.188 | 0.144 | 0.296 | 19.970 | REJECT |
| E4_anchor_reclaim | X3_target3R | 3195 | 0.472 | 1.649 | -0.957 | 0.273 | -0.206 | 0.273 | 0.221 | 0.192 | 0.244 | 0.302 | 0.301 | 0.244 | 0.168 | 0.219 | 38.889 | ADOPT |
| E1_trigger_with_trend | X2_target2R | 528 | 0.455 | 1.800 | -1.047 | 0.247 | -1.010 | 0.247 | 0.123 | 0.022 | 0.236 | 0.259 | 0.253 | 0.240 | 0.109 | 0.216 | 21.453 | ADOPT |
| E4_anchor_reclaim | X2_target2R | 3199 | 0.489 | 1.451 | -0.959 | 0.219 | -0.067 | 0.219 | 0.176 | 0.151 | 0.201 | 0.238 | 0.241 | 0.198 | 0.109 | 0.151 | 34.486 | ADOPT |
| E1b_trigger_counter_trend | X3_target3R | 2536 | 0.388 | 2.175 | -1.046 | 0.205 | -1.016 | 0.205 | 0.136 | 0.091 | 0.141 | 0.288 | 0.209 | 0.201 | 0.168 | 0.227 | 25.928 | REJECT |
| E5_score4 | X3_target3R | 5331 | 0.417 | 1.915 | -1.023 | 0.201 | -1.015 | 0.201 | 0.159 | 0.127 | 0.184 | 0.220 | 0.206 | 0.197 | 0.168 | 0.207 | 32.459 | REJECT |
| E3_stage2_transition | X3_target3R | 2523 | 0.413 | 1.885 | -1.001 | 0.190 | -1.013 | 0.190 | 0.127 | 0.089 | 0.198 | 0.182 | 0.157 | 0.223 | 0.168 | 0.227 | 34.122 | REJECT |
| E5_score4 | X2_target2R | 5635 | 0.451 | 1.608 | -1.021 | 0.163 | -1.008 | 0.163 | 0.128 | 0.109 | 0.146 | 0.182 | 0.170 | 0.157 | 0.109 | 0.143 | 27.853 | ADOPT |
| E1_trigger_with_trend | X1_time10 | 531 | 0.540 | 0.961 | -0.776 | 0.163 | 0.118 | 0.163 | 0.070 | 0.008 | 0.150 | 0.177 | 0.168 | 0.158 | 0.037 | 0.135 | 8.642 | ADOPT |
| E3_stage2_transition | X2_target2R | 2555 | 0.445 | 1.615 | -1.004 | 0.163 | -1.008 | 0.163 | 0.109 | 0.083 | 0.171 | 0.154 | 0.140 | 0.185 | 0.109 | 0.156 | 28.787 | ADOPT |
| E4_anchor_reclaim | X7_stage_drop | 3939 | 0.365 | 1.362 | -0.551 | 0.148 | -0.256 | 0.146 | 0.106 | 0.075 | 0.128 | 0.169 | 0.162 | 0.133 | 0.083 | 0.128 | 23.547 | ADOPT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 2624 | 0.380 | 1.727 | -0.823 | 0.147 | -0.441 | 0.143 | 0.084 | 0.041 | 0.046 | 0.280 | 0.161 | 0.133 | 0.144 | 0.214 | 19.521 | REJECT |
| E5_score4 | X7_stage_drop | 6438 | 0.353 | 1.581 | -0.646 | 0.139 | -0.305 | 0.130 | 0.100 | 0.081 | 0.132 | 0.148 | 0.132 | 0.147 | 0.083 | 0.120 | 22.563 | ADOPT |
| E3_stage2_transition | X5_chandelier3atr | 2877 | 0.392 | 1.376 | -0.665 | 0.136 | -0.281 | 0.130 | 0.084 | 0.057 | 0.130 | 0.142 | 0.097 | 0.174 | 0.144 | 0.211 | 20.599 | REJECT |
| E1b_trigger_counter_trend | X2_target2R | 2542 | 0.425 | 1.731 | -1.047 | 0.133 | -1.012 | 0.133 | 0.073 | 0.037 | 0.070 | 0.215 | 0.150 | 0.118 | 0.109 | 0.158 | 20.971 | REJECT |
| E4_anchor_reclaim | X5_chandelier3atr | 3604 | 0.419 | 1.127 | -0.596 | 0.126 | -0.197 | 0.124 | 0.086 | 0.066 | 0.088 | 0.163 | 0.143 | 0.107 | 0.144 | 0.206 | 21.567 | REJECT |
| E5_score4 | X4_trendline_trail | 6786 | 0.338 | 1.481 | -0.569 | 0.123 | -0.285 | 0.115 | 0.087 | 0.064 | 0.107 | 0.140 | 0.126 | 0.120 | 0.064 | 0.099 | 19.862 | ADOPT |
| E4_anchor_reclaim | X4_trendline_trail | 4313 | 0.335 | 1.278 | -0.474 | 0.113 | -0.252 | 0.111 | 0.075 | 0.058 | 0.087 | 0.139 | 0.121 | 0.105 | 0.064 | 0.109 | 19.698 | ADOPT |
| E5_score4 | X5_chandelier3atr | 6573 | 0.389 | 1.364 | -0.689 | 0.109 | -0.287 | 0.105 | 0.075 | 0.052 | 0.104 | 0.114 | 0.093 | 0.126 | 0.144 | 0.187 | 19.493 | REJECT |
| E3_stage2_transition | X7_stage_drop | 3145 | 0.318 | 1.435 | -0.514 | 0.106 | -0.284 | 0.102 | 0.056 | 0.027 | 0.110 | 0.102 | 0.063 | 0.149 | 0.083 | 0.137 | 18.258 | REJECT |
| E2_exhaustion_confluence | X3_target3R | 1268 | 0.324 | 2.596 | -1.094 | 0.102 | -1.034 | 0.102 | 0.003 | -0.042 | 0.051 | 0.159 | 0.139 | 0.068 | 0.168 | 0.250 | 15.532 | REJECT |
| E3_stage2_transition | X4_trendline_trail | 3150 | 0.287 | 1.278 | -0.387 | 0.091 | -0.223 | 0.087 | 0.048 | 0.025 | 0.081 | 0.103 | 0.065 | 0.118 | 0.064 | 0.114 | 13.738 | REJECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 1285 | 0.317 | 2.384 | -0.974 | 0.090 | -1.012 | 0.071 | -0.028 | -0.090 | 0.024 | 0.163 | 0.143 | 0.040 | 0.144 | 0.242 | 15.659 | REJECT |
| E4_anchor_reclaim | X6_partial1R_then_line | 4319 | 0.383 | 0.951 | -0.476 | 0.070 | -0.218 | 0.070 | 0.044 | 0.025 | 0.048 | 0.093 | 0.077 | 0.064 | 0.011 | 0.035 | 19.310 | ADOPT |
| E1_trigger_with_trend | X7_stage_drop | 559 | 0.445 | 0.484 | -0.266 | 0.068 | -0.046 | 0.066 | 0.005 | -0.022 | 0.022 | 0.120 | 0.039 | 0.098 | 0.083 | 0.202 | 3.669 | REJECT |
| E5_score4 | X6_partial1R_then_line | 6877 | 0.411 | 0.975 | -0.575 | 0.063 | -0.212 | 0.062 | 0.038 | 0.024 | 0.048 | 0.079 | 0.066 | 0.059 | 0.011 | 0.031 | 19.051 | ADOPT |
| E1_trigger_with_trend | X4_trendline_trail | 559 | 0.447 | 0.462 | -0.262 | 0.062 | -0.043 | 0.059 | 0.000 | -0.028 | 0.005 | 0.125 | 0.040 | 0.084 | 0.064 | 0.185 | 3.231 | REJECT |
| E3_stage2_transition | X1_time10 | 3029 | 0.506 | 0.716 | -0.645 | 0.044 | 0.008 | 0.044 | 0.012 | -0.006 | 0.044 | 0.045 | 0.035 | 0.054 | 0.037 | 0.080 | 9.127 | REJECT |
| E3_stage2_transition | X6_partial1R_then_line | 3150 | 0.328 | 0.925 | -0.387 | 0.043 | -0.203 | 0.043 | 0.015 | -0.003 | 0.035 | 0.052 | 0.028 | 0.059 | 0.011 | 0.042 | 13.477 | PROMISING (not significant after correction) |
| E4_anchor_reclaim | X1_time10 | 4002 | 0.522 | 0.631 | -0.602 | 0.042 | 0.036 | 0.042 | 0.017 | -0.000 | 0.016 | 0.067 | 0.045 | 0.038 | 0.037 | 0.074 | 9.301 | REJECT |
| E2_exhaustion_confluence | X2_target2R | 1273 | 0.380 | 1.893 | -1.098 | 0.039 | -1.028 | 0.039 | -0.044 | -0.094 | -0.007 | 0.092 | 0.047 | 0.032 | 0.109 | 0.178 | 11.587 | REJECT |
| E5_score4 | X1_time10 | 7634 | 0.500 | 0.771 | -0.696 | 0.038 | 0.001 | 0.038 | 0.015 | 0.001 | 0.024 | 0.052 | 0.042 | 0.033 | 0.037 | 0.065 | 8.941 | REJECT |
| E1_trigger_with_trend | X6_partial1R_then_line | 559 | 0.449 | 0.404 | -0.262 | 0.037 | -0.040 | 0.037 | -0.011 | -0.036 | -0.006 | 0.084 | 0.001 | 0.074 | 0.011 | 0.084 | 3.229 | REJECT |
| E1b_trigger_counter_trend | X1_time10 | 2637 | 0.480 | 0.963 | -0.821 | 0.035 | -0.056 | 0.035 | -0.008 | -0.040 | 0.007 | 0.073 | 0.040 | 0.031 | 0.037 | 0.081 | 8.352 | REJECT |
| E1b_trigger_counter_trend | X7_stage_drop | 2823 | 0.454 | 0.353 | -0.320 | -0.014 | -0.035 | -0.014 | -0.034 | -0.043 | -0.016 | -0.013 | -0.002 | -0.026 | 0.083 | 0.139 | 2.233 | REJECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 2823 | 0.456 | 0.348 | -0.319 | -0.015 | -0.034 | -0.015 | -0.035 | -0.043 | -0.019 | -0.011 | -0.004 | -0.026 | 0.064 | 0.118 | 2.147 | REJECT |
| E1b_trigger_counter_trend | X6_partial1R_then_line | 2823 | 0.459 | 0.339 | -0.319 | -0.017 | -0.031 | -0.017 | -0.036 | -0.045 | -0.019 | -0.014 | -0.008 | -0.026 | 0.011 | 0.043 | 2.146 | REJECT |
| E2_exhaustion_confluence | X7_stage_drop | 1291 | 0.456 | 0.486 | -0.461 | -0.029 | -0.039 | -0.029 | -0.067 | -0.096 | -0.021 | -0.038 | -0.037 | -0.021 | 0.083 | 0.165 | 2.207 | REJECT |
| E2_exhaustion_confluence | X4_trendline_trail | 1291 | 0.455 | 0.472 | -0.461 | -0.036 | -0.039 | -0.036 | -0.072 | -0.096 | -0.034 | -0.038 | -0.040 | -0.032 | 0.064 | 0.148 | 2.101 | REJECT |
| E2_exhaustion_confluence | X6_partial1R_then_line | 1291 | 0.461 | 0.455 | -0.457 | -0.037 | -0.033 | -0.037 | -0.070 | -0.096 | -0.036 | -0.037 | -0.041 | -0.033 | 0.011 | 0.055 | 2.097 | REJECT |
| E2_exhaustion_confluence | X1_time10 | 1285 | 0.394 | 1.380 | -0.969 | -0.044 | -0.718 | -0.046 | -0.123 | -0.171 | -0.041 | -0.047 | -0.010 | -0.077 | 0.037 | 0.100 | 7.148 | REJECT |

### Exit rules ranked (trade-weighted across setups)

| exit | trades | mean_expectancy | random_mean | edge_over_random |
|---|---|---|---|---|
| X3_target3R | 15,380 | 0.211 | 0.168 | 0.043 |
| X2_target2R | 15,732 | 0.163 | 0.109 | 0.054 |
| X5_chandelier3atr | 17,492 | 0.126 | 0.144 | -0.018 |
| X7_stage_drop | 18,195 | 0.098 | 0.083 | 0.015 |
| X4_trendline_trail | 18,922 | 0.082 | 0.064 | 0.018 |
| X6_partial1R_then_line | 19,019 | 0.042 | 0.011 | 0.031 |
| X1_time10 | 19,118 | 0.037 | 0.037 | 0.000 |

## P1b · Sizing (fixed-fractional, max open positions = 5)

| setup | exit | risk_pct | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X3_target3R | 0.005 | 0.020 | -0.100 | 0.198 | 169,069 |
| E1_trigger_with_trend | X3_target3R | 0.010 | 0.038 | -0.191 | 0.197 | 269,616 |
| E1_trigger_with_trend | X3_target3R | 0.020 | 0.068 | -0.349 | 0.194 | 582,476 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.005 | 0.021 | -0.078 | 0.272 | 175,471 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.010 | 0.040 | -0.151 | 0.268 | 289,949 |
| E1_trigger_with_trend | X5_chandelier3atr | 0.020 | 0.074 | -0.284 | 0.260 | 676,310 |
| E4_anchor_reclaim | X3_target3R | 0.005 | 0.029 | -0.125 | 0.231 | 215,361 |
| E4_anchor_reclaim | X3_target3R | 0.010 | 0.056 | -0.236 | 0.236 | 431,954 |
| E4_anchor_reclaim | X3_target3R | 0.020 | 0.104 | -0.422 | 0.246 | 1,430,638 |

## P2 · Market regime (SPY > 200-day average and Trend line rising)

| setup | exit | n_on | exp_on | n_off | exp_off | diff | diff_ci_low | verdict |
|---|---|---|---|---|---|---|---|---|
| E1_trigger_with_trend | X4_trendline_trail | 236 | 0.056 | 323 | 0.066 | -0.010 | -0.205 | NO CLEAR EFFECT |
| E1_trigger_with_trend | X5_chandelier3atr | 225 | 0.072 | 304 | 0.444 | -0.371 | -0.806 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X4_trendline_trail | 748 | 0.004 | 2075 | -0.022 | 0.026 | -0.035 | NO CLEAR EFFECT |
| E1b_trigger_counter_trend | X5_chandelier3atr | 696 | 0.202 | 1928 | 0.127 | 0.075 | -0.141 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X4_trendline_trail | 314 | -0.086 | 977 | -0.020 | -0.067 | -0.185 | NO CLEAR EFFECT |
| E2_exhaustion_confluence | X5_chandelier3atr | 311 | -0.008 | 974 | 0.121 | -0.129 | -0.500 | NO CLEAR EFFECT |
| E3_stage2_transition | X4_trendline_trail | 1875 | 0.089 | 1275 | 0.095 | -0.006 | -0.143 | NO CLEAR EFFECT |
| E3_stage2_transition | X5_chandelier3atr | 1714 | 0.156 | 1163 | 0.106 | 0.050 | -0.097 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X4_trendline_trail | 2613 | 0.124 | 1700 | 0.096 | 0.028 | -0.080 | NO CLEAR EFFECT |
| E4_anchor_reclaim | X5_chandelier3atr | 2225 | 0.135 | 1379 | 0.110 | 0.025 | -0.072 | NO CLEAR EFFECT |
| E5_score4 | X4_trendline_trail | 4458 | 0.141 | 2328 | 0.088 | 0.053 | -0.046 | NO CLEAR EFFECT |
| E5_score4 | X5_chandelier3atr | 4418 | 0.124 | 2155 | 0.078 | 0.046 | -0.060 | NO CLEAR EFFECT |

## P3 · Earnings drift (stocks)

| test | n | mean | mean_vs_spy | hit_vs_spy | ci_low |
|---|---|---|---|---|---|
| Positive earnings gap → hold 20 bars | 761 | 0.016 | 0.009 | 0.532 |  |
| IFI setups ≤20 bars after positive gap (R, X4) | 810 | 0.164 |  |  | 0.084 |
| Same setups at other times (R, X4) | 18112 | 0.079 |  |  | 0.061 |

## P4 · Portfolio heat (E1_trigger_with_trend + X3_target3R)

| rule | cagr | max_dd | mar | final |
|---|---|---|---|---|
| No sector cap | 0.028 | -0.146 | 0.195 | 212,747 |
| Max 1 open per sector | 0.033 | -0.127 | 0.261 | 240,001 |

## P6 · Playbook portfolio (E4_anchor_reclaim + E1_trigger_with_trend, exit X3_target3R, 1 per symbol, 1 per sector, max 5 open)

| risk | trades | trades_per_year | expectancy | win_rate | longest_losing_streak | cagr | max_dd | mar | final |
|---|---|---|---|---|---|---|---|---|---|
| 0.50% | 1279 | 47.417 | 0.272 | 0.458 | 14 | 0.041 | -0.076 | 0.547 | 298,111 |
| 0.75% | 1279 | 47.417 | 0.272 | 0.458 | 14 | 0.061 | -0.112 | 0.551 | 499,868 |
| 1.00% | 1279 | 47.417 | 0.272 | 0.458 | 14 | 0.081 | -0.146 | 0.555 | 822,736 |

## E6 · Playbook E4 after a positive earnings gap (stocks)

| group | n | expectancy | ci_low | verdict |
|---|---|---|---|---|
| E4 ≤20 bars after positive gap | 201 | 0.427 |  |  |
| E4 at other times | 2994 | 0.262 |  |  |
| Difference (95% CI low) | 3195 | 0.165 | -0.001 | NO CLEAR EFFECT |

---
**How to read verdicts.** ADOPT = ≥ min trades, bootstrap CI above 0 after correcting for the number of tests, positive in both time halves and both symbol halves, and better than random entries with the same exits. PROMISING = everything except significance. UNSTABLE = fails a half. REJECT = not positive or not better than random.