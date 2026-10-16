# JOB tokyo-fix-stop-sweep | sweep | tokyo_fix_gotobi@v1 | 2026-10-16 01:08 UTC | 45 runs in 152s
Q: Does tokyo_fix_gotobi@v1 earn more with a 10, 15, 25 or 30 pip stop instead of 20?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 4 variants besides the version itself: the best of 5 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | 3Y | 492 | +87.9 | +0.179 ±0.051 | screen ✓ |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=10 | 3Y | 492 | +145.5 | +0.296 ±0.099 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=10 | 5Y | 813 | +210.5 | +0.259 ±0.071 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=10 | 10Y | 1629 | +188.9 | +0.116 ±0.045 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=15 | 3Y | 492 | +104.5 | +0.212 ±0.068 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=15 | 5Y | 813 | +160.0 | +0.197 ±0.049 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=15 | 10Y | 1629 | +150.7 | +0.093 ±0.031 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=25 | 3Y | 492 | +73.5 | +0.149 ±0.041 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=25 | 5Y | 813 | +111.6 | +0.137 ±0.029 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=25 | 10Y | 1629 | +108.7 | +0.067 ±0.019 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=30 | 3Y | 492 | +64.0 | +0.130 ±0.034 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=30 | 5Y | 813 | +94.6 | +0.116 ±0.024 | screen ✓ |
| tokyo_fix_gotobi@v1 | stop_pips=30 | 10Y | 1629 | +95.4 | +0.059 ±0.015 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base (stop_pips=20) | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | USDJPY | M5 | 3Y | 164 | +62.2 | +0.379 ±0.177 | 2.025 | 8.9 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | USDJPY | M5 | 5Y | 271 | +92.1 | +0.340 ±0.124 | 2.04 | 8.9 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | USDJPY | M5 | 10Y | 543 | +92.9 | +0.171 ±0.074 | 1.543 | 12.4 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | EURJPY | M5 | 3Y | 164 | +54.3 | +0.331 ±0.155 | 2.066 | 7.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | EURJPY | M5 | 5Y | 271 | +74.0 | +0.273 ±0.114 | 1.871 | 7.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | EURJPY | M5 | 10Y | 543 | +64.7 | +0.119 ±0.071 | 1.36 | 16.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | GBPJPY | M5 | 3Y | 164 | +29.1 | +0.177 ±0.180 | 1.381 | 13.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | GBPJPY | M5 | 5Y | 271 | +44.4 | +0.164 ±0.131 | 1.373 | 13.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=10 | GBPJPY | M5 | 10Y | 543 | +31.3 | +0.058 ±0.085 | 1.131 | 24.1 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | USDJPY | M5 | 3Y | 164 | +42.6 | +0.260 ±0.122 | 2.022 | 6.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | USDJPY | M5 | 5Y | 271 | +66.4 | +0.245 ±0.085 | 2.132 | 6.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | USDJPY | M5 | 10Y | 543 | +68.5 | +0.126 ±0.051 | 1.606 | 10.1 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | EURJPY | M5 | 3Y | 164 | +36.8 | +0.224 ±0.108 | 2.035 | 7.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | EURJPY | M5 | 5Y | 271 | +55.7 | +0.206 ±0.077 | 2.058 | 7.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | EURJPY | M5 | 10Y | 543 | +51.3 | +0.094 ±0.049 | 1.443 | 10.5 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | GBPJPY | M5 | 3Y | 164 | +25.1 | +0.153 ±0.124 | 1.517 | 9.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | GBPJPY | M5 | 5Y | 271 | +37.9 | +0.140 ±0.090 | 1.5 | 9.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=15 | GBPJPY | M5 | 10Y | 543 | +31.0 | +0.057 ±0.058 | 1.199 | 16.7 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | USDJPY | M5 | 3Y | 164 | +29.4 | +0.179 ±0.072 | 2.335 | 3.2 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | USDJPY | M5 | 5Y | 271 | +44.4 | +0.164 ±0.050 | 2.41 | 3.2 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | USDJPY | M5 | 10Y | 543 | +48.4 | +0.089 ±0.030 | 1.784 | 5.1 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | EURJPY | M5 | 3Y | 164 | +23.9 | +0.146 ±0.066 | 2.175 | 3.0 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | EURJPY | M5 | 5Y | 271 | +36.4 | +0.134 ±0.046 | 2.232 | 3.0 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | EURJPY | M5 | 10Y | 543 | +34.5 | +0.064 ±0.030 | 1.517 | 5.9 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | GBPJPY | M5 | 3Y | 164 | +20.2 | +0.123 ±0.075 | 1.772 | 3.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | GBPJPY | M5 | 5Y | 271 | +30.8 | +0.114 ±0.054 | 1.773 | 3.6 |  |
| tokyo_fix_gotobi@v1 | stop_pips=25 | GBPJPY | M5 | 10Y | 543 | +25.8 | +0.047 ±0.036 | 1.289 | 10.2 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | USDJPY | M5 | 3Y | 164 | +25.0 | +0.152 ±0.060 | 2.392 | 2.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | EURJPY | M5 | 3Y | 164 | +21.0 | +0.128 ±0.054 | 2.327 | 2.7 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | GBPJPY | M5 | 3Y | 164 | +18.0 | +0.109 ±0.062 | 1.867 | 2.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v1 | stop_pips=30 | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
