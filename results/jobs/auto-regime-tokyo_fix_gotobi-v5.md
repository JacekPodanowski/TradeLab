# JOB auto-regime-tokyo_fix_gotobi-v5 | filter | tokyo_fix_gotobi@v5 | 2026-10-20 01:27 UTC | 54 runs in 590s
Q: Does tokyo_fix_gotobi@v5 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | 5Y | 813 | +94.6 | +0.116 ±0.024 | +4.60 | screen ✓ |
| tokyo_fix_gotobi@v5 | base | 10Y | 1629 | +95.4 | +0.059 ±0.015 | +3.79 | screen ✓ |
| tokyo_fix_gotobi@v5 | +vol_calm | 5Y | 176 | +11.3 | +0.064 ±0.047 | +1.62 | screen ✓ |
| tokyo_fix_gotobi@v5 | +vol_calm | 10Y | 381 | +9.5 | +0.025 ±0.030 | +1.05 | screen ✓ |
| tokyo_fix_gotobi@v5 | -vol_calm | 5Y | 637 | +83.3 | +0.131 ±0.028 | +4.57 | screen ✓ |
| tokyo_fix_gotobi@v5 | -vol_calm | 10Y | 1248 | +85.9 | +0.069 ±0.018 | +3.93 | screen ✓ |
| tokyo_fix_gotobi@v5 | +vol_expanding | 5Y | 297 | +45.1 | +0.152 ±0.044 | +3.43 | screen ✓ |
| tokyo_fix_gotobi@v5 | +vol_expanding | 10Y | 541 | +48.4 | +0.089 ±0.029 | +3.23 | screen ✓ |
| tokyo_fix_gotobi@v5 | -vol_expanding | 5Y | 516 | +49.5 | +0.096 ±0.029 | +3.41 | screen ✓ |
| tokyo_fix_gotobi@v5 | -vol_expanding | 10Y | 1088 | +47.0 | +0.043 ±0.018 | +2.54 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d1_uptrend | 5Y | 639 | +58.8 | +0.092 ±0.026 | +3.63 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d1_uptrend | 10Y | 995 | +54.6 | +0.055 ±0.019 | +2.98 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d1_uptrend | 5Y | 174 | +35.8 | +0.206 ±0.061 | +3.43 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d1_uptrend | 10Y | 508 | +32.9 | +0.065 ±0.029 | +2.47 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | 5Y | 82 | +20.4 | +0.249 ±0.084 | +3.00 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | 10Y | 456 | +14.9 | +0.033 ±0.027 | +1.37 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | 5Y | 731 | +74.2 | +0.101 ±0.025 | +4.01 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | 10Y | 1014 | +74.0 | +0.073 ±0.020 | +3.73 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
| tokyo_fix_gotobi@v5 | +vol_calm | USDJPY | M5 | 5Y | 38 | +1.8 | +0.048 ±0.110 | 1.379 | 2.1 | n<100 |
| tokyo_fix_gotobi@v5 | +vol_calm | USDJPY | M5 | 10Y | 59 | +1.7 | +0.029 ±0.080 | 1.239 | 2.1 | n<100 |
| tokyo_fix_gotobi@v5 | +vol_calm | EURJPY | M5 | 5Y | 55 | +2.5 | +0.045 ±0.069 | 1.582 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +vol_calm | EURJPY | M5 | 10Y | 113 | +1.1 | +0.010 ±0.045 | 1.105 | 2.6 |  |
| tokyo_fix_gotobi@v5 | +vol_calm | GBPJPY | M5 | 5Y | 83 | +7.0 | +0.084 ±0.075 | 1.805 | 2.3 | n<100 |
| tokyo_fix_gotobi@v5 | +vol_calm | GBPJPY | M5 | 10Y | 209 | +6.7 | +0.032 ±0.042 | 1.272 | 5.1 |  |
| tokyo_fix_gotobi@v5 | -vol_calm | USDJPY | M5 | 5Y | 233 | +35.4 | +0.152 ±0.045 | 2.677 | 2.0 |  |
| tokyo_fix_gotobi@v5 | -vol_calm | USDJPY | M5 | 10Y | 484 | +39.1 | +0.081 ±0.026 | 1.89 | 3.4 |  |
| tokyo_fix_gotobi@v5 | -vol_calm | EURJPY | M5 | 5Y | 216 | +28.6 | +0.132 ±0.045 | 2.46 | 2.7 |  |
| tokyo_fix_gotobi@v5 | -vol_calm | EURJPY | M5 | 10Y | 430 | +29.7 | +0.069 ±0.028 | 1.686 | 3.0 |  |
| tokyo_fix_gotobi@v5 | -vol_calm | GBPJPY | M5 | 5Y | 188 | +19.3 | +0.102 ±0.056 | 1.804 | 2.6 |  |
| tokyo_fix_gotobi@v5 | -vol_calm | GBPJPY | M5 | 10Y | 334 | +17.1 | +0.051 ±0.040 | 1.361 | 5.0 |  |
| tokyo_fix_gotobi@v5 | +vol_expanding | USDJPY | M5 | 5Y | 133 | +19.1 | +0.143 ±0.065 | 2.313 | 2.3 |  |
| tokyo_fix_gotobi@v5 | +vol_expanding | USDJPY | M5 | 10Y | 260 | +21.3 | +0.082 ±0.038 | 1.802 | 2.6 |  |
| tokyo_fix_gotobi@v5 | +vol_expanding | EURJPY | M5 | 5Y | 96 | +14.4 | +0.150 ±0.071 | 2.704 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +vol_expanding | EURJPY | M5 | 10Y | 174 | +14.3 | +0.082 ±0.048 | 1.785 | 2.9 |  |
| tokyo_fix_gotobi@v5 | +vol_expanding | GBPJPY | M5 | 5Y | 68 | +11.7 | +0.172 ±0.102 | 2.58 | 1.7 | n<100 |
| tokyo_fix_gotobi@v5 | +vol_expanding | GBPJPY | M5 | 10Y | 107 | +12.8 | +0.119 ±0.080 | 1.903 | 2.5 |  |
| tokyo_fix_gotobi@v5 | -vol_expanding | USDJPY | M5 | 5Y | 138 | +18.2 | +0.132 ±0.054 | 2.588 | 2.2 |  |
| tokyo_fix_gotobi@v5 | -vol_expanding | USDJPY | M5 | 10Y | 283 | +19.5 | +0.069 ±0.033 | 1.797 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -vol_expanding | EURJPY | M5 | 5Y | 175 | +16.7 | +0.095 ±0.045 | 2.083 | 3.0 |  |
| tokyo_fix_gotobi@v5 | -vol_expanding | EURJPY | M5 | 10Y | 369 | +16.5 | +0.045 ±0.028 | 1.464 | 4.5 |  |
| tokyo_fix_gotobi@v5 | -vol_expanding | GBPJPY | M5 | 5Y | 203 | +14.6 | +0.072 ±0.049 | 1.577 | 2.7 |  |
| tokyo_fix_gotobi@v5 | -vol_expanding | GBPJPY | M5 | 10Y | 436 | +11.0 | +0.025 ±0.031 | 1.191 | 6.9 |  |
| tokyo_fix_gotobi@v5 | +d1_uptrend | USDJPY | M5 | 5Y | 198 | +22.0 | +0.111 ±0.046 | 2.141 | 3.5 |  |
| tokyo_fix_gotobi@v5 | +d1_uptrend | USDJPY | M5 | 10Y | 302 | +23.4 | +0.077 ±0.034 | 1.813 | 3.5 |  |
| tokyo_fix_gotobi@v5 | +d1_uptrend | EURJPY | M5 | 5Y | 217 | +21.0 | +0.097 ±0.041 | 2.078 | 2.7 |  |
| tokyo_fix_gotobi@v5 | +d1_uptrend | EURJPY | M5 | 10Y | 335 | +19.0 | +0.057 ±0.031 | 1.571 | 3.2 |  |
| tokyo_fix_gotobi@v5 | +d1_uptrend | GBPJPY | M5 | 5Y | 224 | +15.8 | +0.071 ±0.047 | 1.576 | 2.8 |  |
| tokyo_fix_gotobi@v5 | +d1_uptrend | GBPJPY | M5 | 10Y | 358 | +12.2 | +0.034 ±0.035 | 1.261 | 5.5 |  |
| tokyo_fix_gotobi@v5 | -d1_uptrend | USDJPY | M5 | 5Y | 73 | +15.3 | +0.209 ±0.093 | 3.275 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | -d1_uptrend | USDJPY | M5 | 10Y | 199 | +15.3 | +0.077 ±0.043 | 1.828 | 2.1 |  |
| tokyo_fix_gotobi@v5 | -d1_uptrend | EURJPY | M5 | 5Y | 54 | +10.1 | +0.187 ±0.103 | 3.298 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | -d1_uptrend | EURJPY | M5 | 10Y | 166 | +9.3 | +0.056 ±0.047 | 1.555 | 3.6 |  |
| tokyo_fix_gotobi@v5 | -d1_uptrend | GBPJPY | M5 | 5Y | 47 | +10.4 | +0.222 ±0.131 | 3.016 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | -d1_uptrend | GBPJPY | M5 | 10Y | 143 | +8.3 | +0.058 ±0.062 | 1.427 | 6.6 |  |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | USDJPY | M5 | 5Y | 37 | +11.2 | +0.303 ±0.138 | 4.556 | 0.9 | n<100 |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | USDJPY | M5 | 10Y | 174 | +14.4 | +0.083 ±0.045 | 1.948 | 2.2 |  |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | EURJPY | M5 | 5Y | 25 | +5.5 | +0.220 ±0.130 | 4.15 | 0.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | EURJPY | M5 | 10Y | 139 | +2.7 | +0.020 ±0.045 | 1.185 | 4.3 |  |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | GBPJPY | M5 | 5Y | 20 | +3.7 | +0.186 ±0.168 | 2.756 | 0.9 | n<100 |
| tokyo_fix_gotobi@v5 | +d1_mom12_with | GBPJPY | M5 | 10Y | 143 | -2.3 | -0.016 ±0.050 | 0.892 | 6.6 |  |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | USDJPY | M5 | 5Y | 234 | +26.1 | +0.111 ±0.043 | 2.142 | 2.8 |  |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | USDJPY | M5 | 10Y | 316 | +24.0 | +0.076 ±0.034 | 1.778 | 4.0 |  |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | EURJPY | M5 | 5Y | 246 | +25.6 | +0.104 ±0.040 | 2.157 | 2.7 |  |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | EURJPY | M5 | 10Y | 351 | +26.5 | +0.076 ±0.032 | 1.791 | 2.7 |  |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | GBPJPY | M5 | 5Y | 251 | +22.5 | +0.090 ±0.047 | 1.738 | 2.8 |  |
| tokyo_fix_gotobi@v5 | -d1_mom12_with | GBPJPY | M5 | 10Y | 347 | +23.5 | +0.068 ±0.038 | 1.542 | 3.6 |  |
