# JOB auto-regime-tokyo_fix_gotobi-v1 | filter | tokyo_fix_gotobi@v1 | 2026-10-15 13:15 UTC | 42 runs in 400s
Q: Does tokyo_fix_gotobi@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |
| tokyo_fix_gotobi@v1 | +vol_calm | 5Y | 176 | +17.9 | +0.102 ±0.069 | screen ✓ |
| tokyo_fix_gotobi@v1 | +vol_calm | 10Y | 381 | +14.7 | +0.039 ±0.044 | screen ✓ |
| tokyo_fix_gotobi@v1 | -vol_calm | 5Y | 637 | +117.0 | +0.184 ±0.042 | screen ✓ |
| tokyo_fix_gotobi@v1 | -vol_calm | 10Y | 1248 | +111.7 | +0.090 ±0.027 | screen ✓ |
| tokyo_fix_gotobi@v1 | +vol_expanding | 5Y | 297 | +62.3 | +0.210 ±0.066 | screen ✓ |
| tokyo_fix_gotobi@v1 | +vol_expanding | 10Y | 541 | +62.3 | +0.115 ±0.044 | screen ✓ |
| tokyo_fix_gotobi@v1 | -vol_expanding | 5Y | 516 | +72.6 | +0.141 ±0.043 | screen ✓ |
| tokyo_fix_gotobi@v1 | -vol_expanding | 10Y | 1088 | +64.1 | +0.059 ±0.027 | screen ✓ |
| tokyo_fix_gotobi@v1 | +d1_uptrend | 5Y | 573 | +78.9 | +0.138 ±0.042 | screen ✓ |
| tokyo_fix_gotobi@v1 | +d1_uptrend | 10Y | 995 | +75.7 | +0.076 ±0.029 | screen ✓ |
| tokyo_fix_gotobi@v1 | -d1_uptrend | 5Y | 158 | +49.0 | +0.310 ±0.101 | screen ✓ |
| tokyo_fix_gotobi@v1 | -d1_uptrend | 10Y | 508 | +47.4 | +0.093 ±0.042 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | +vol_calm | USDJPY | M5 | 5Y | 38 | +3.2 | +0.084 ±0.159 | 1.461 | 2.7 | n<100 |
| tokyo_fix_gotobi@v1 | +vol_calm | USDJPY | M5 | 10Y | 59 | +2.6 | +0.044 ±0.119 | 1.245 | 2.7 | n<100 |
| tokyo_fix_gotobi@v1 | +vol_calm | EURJPY | M5 | 5Y | 55 | +3.7 | +0.067 ±0.103 | 1.572 | 1.6 | n<100 |
| tokyo_fix_gotobi@v1 | +vol_calm | EURJPY | M5 | 10Y | 113 | +2.1 | +0.019 ±0.065 | 1.14 | 3.3 |  |
| tokyo_fix_gotobi@v1 | +vol_calm | GBPJPY | M5 | 5Y | 83 | +11.0 | +0.133 ±0.109 | 1.881 | 2.6 | n<100 |
| tokyo_fix_gotobi@v1 | +vol_calm | GBPJPY | M5 | 10Y | 209 | +10.0 | +0.048 ±0.063 | 1.27 | 7.8 |  |
| tokyo_fix_gotobi@v1 | -vol_calm | USDJPY | M5 | 5Y | 233 | +49.8 | +0.214 ±0.069 | 2.427 | 3.0 |  |
| tokyo_fix_gotobi@v1 | -vol_calm | USDJPY | M5 | 10Y | 484 | +53.2 | +0.110 ±0.040 | 1.754 | 4.6 |  |
| tokyo_fix_gotobi@v1 | -vol_calm | EURJPY | M5 | 5Y | 216 | +41.9 | +0.194 ±0.067 | 2.381 | 3.5 |  |
| tokyo_fix_gotobi@v1 | -vol_calm | EURJPY | M5 | 10Y | 430 | +39.6 | +0.092 ±0.043 | 1.567 | 5.5 |  |
| tokyo_fix_gotobi@v1 | -vol_calm | GBPJPY | M5 | 5Y | 188 | +25.3 | +0.134 ±0.085 | 1.651 | 7.6 |  |
| tokyo_fix_gotobi@v1 | -vol_calm | GBPJPY | M5 | 10Y | 334 | +18.9 | +0.057 ±0.061 | 1.246 | 9.6 |  |
| tokyo_fix_gotobi@v1 | +vol_expanding | USDJPY | M5 | 5Y | 133 | +27.7 | +0.208 ±0.097 | 2.226 | 3.1 |  |
| tokyo_fix_gotobi@v1 | +vol_expanding | USDJPY | M5 | 10Y | 260 | +28.5 | +0.110 ±0.058 | 1.672 | 3.7 |  |
| tokyo_fix_gotobi@v1 | +vol_expanding | EURJPY | M5 | 5Y | 96 | +20.4 | +0.213 ±0.107 | 2.484 | 2.4 | n<100 |
| tokyo_fix_gotobi@v1 | +vol_expanding | EURJPY | M5 | 10Y | 174 | +18.9 | +0.109 ±0.073 | 1.64 | 4.3 |  |
| tokyo_fix_gotobi@v1 | +vol_expanding | GBPJPY | M5 | 5Y | 68 | +14.2 | +0.208 ±0.160 | 2.034 | 4.4 | n<100 |
| tokyo_fix_gotobi@v1 | +vol_expanding | GBPJPY | M5 | 10Y | 107 | +14.9 | +0.139 ±0.124 | 1.602 | 4.4 |  |
| tokyo_fix_gotobi@v1 | -vol_expanding | USDJPY | M5 | 5Y | 138 | +25.3 | +0.183 ±0.083 | 2.317 | 2.8 |  |
| tokyo_fix_gotobi@v1 | -vol_expanding | USDJPY | M5 | 10Y | 283 | +27.3 | +0.097 ±0.050 | 1.705 | 3.3 |  |
| tokyo_fix_gotobi@v1 | -vol_expanding | EURJPY | M5 | 5Y | 175 | +25.1 | +0.144 ±0.066 | 2.094 | 3.9 |  |
| tokyo_fix_gotobi@v1 | -vol_expanding | EURJPY | M5 | 10Y | 369 | +22.7 | +0.062 ±0.042 | 1.412 | 7.1 |  |
| tokyo_fix_gotobi@v1 | -vol_expanding | GBPJPY | M5 | 5Y | 203 | +22.1 | +0.109 ±0.072 | 1.588 | 4.5 |  |
| tokyo_fix_gotobi@v1 | -vol_expanding | GBPJPY | M5 | 10Y | 436 | +14.0 | +0.032 ±0.047 | 1.157 | 11.4 |  |
| tokyo_fix_gotobi@v1 | +d1_uptrend | USDJPY | M5 | 5Y | 198 | +31.4 | +0.159 ±0.070 | 2.027 | 4.8 |  |
| tokyo_fix_gotobi@v1 | +d1_uptrend | USDJPY | M5 | 10Y | 302 | +32.9 | +0.109 ±0.052 | 1.723 | 4.9 |  |
| tokyo_fix_gotobi@v1 | +d1_uptrend | EURJPY | M5 | 5Y | 188 | +28.8 | +0.153 ±0.067 | 2.077 | 3.5 |  |
| tokyo_fix_gotobi@v1 | +d1_uptrend | EURJPY | M5 | 10Y | 335 | +28.5 | +0.085 ±0.046 | 1.57 | 5.0 |  |
| tokyo_fix_gotobi@v1 | +d1_uptrend | GBPJPY | M5 | 5Y | 187 | +18.7 | +0.100 ±0.081 | 1.474 | 6.4 |  |
| tokyo_fix_gotobi@v1 | +d1_uptrend | GBPJPY | M5 | 10Y | 358 | +14.3 | +0.040 ±0.053 | 1.193 | 9.9 |  |
| tokyo_fix_gotobi@v1 | -d1_uptrend | USDJPY | M5 | 5Y | 73 | +21.6 | +0.296 ±0.141 | 2.926 | 1.5 | n<100 |
| tokyo_fix_gotobi@v1 | -d1_uptrend | USDJPY | M5 | 10Y | 199 | +22.2 | +0.112 ±0.064 | 1.785 | 2.6 |  |
| tokyo_fix_gotobi@v1 | -d1_uptrend | EURJPY | M5 | 5Y | 42 | +12.8 | +0.305 ±0.197 | 2.893 | 1.7 | n<100 |
| tokyo_fix_gotobi@v1 | -d1_uptrend | EURJPY | M5 | 10Y | 166 | +12.6 | +0.076 ±0.070 | 1.478 | 5.5 |  |
| tokyo_fix_gotobi@v1 | -d1_uptrend | GBPJPY | M5 | 5Y | 43 | +14.6 | +0.340 ±0.210 | 2.889 | 2.1 | n<100 |
| tokyo_fix_gotobi@v1 | -d1_uptrend | GBPJPY | M5 | 10Y | 143 | +12.5 | +0.088 ±0.091 | 1.434 | 9.2 |  |
