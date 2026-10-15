# JOB tokyo-fix-hold-sweep | sweep | tokyo_fix_gotobi@v1 | 2026-10-15 13:51 UTC | 45 runs in 127s
Q: Does tokyo_fix_gotobi@v1 earn more holding 15, 20, 30 or 40 minutes instead of 25?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 4 variants besides the version itself: the best of 5 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | 3Y | 492 | +87.9 | +0.179 ±0.051 | screen ✓ |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=3 | 3Y | 492 | +57.0 | +0.116 ±0.047 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=3 | 5Y | 813 | +80.5 | +0.099 ±0.032 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=3 | 10Y | 1629 | +60.2 | +0.037 ±0.020 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=4 | 3Y | 492 | +69.9 | +0.142 ±0.050 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=4 | 5Y | 813 | +105.6 | +0.130 ±0.035 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=4 | 10Y | 1629 | +91.9 | +0.056 ±0.022 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=6 | 3Y | 492 | +87.9 | +0.179 ±0.051 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=6 | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=6 | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=8 | 3Y | 492 | +87.9 | +0.179 ±0.051 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=8 | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | hold_bars=8 | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base (hold_bars=5) | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | USDJPY | M5 | 3Y | 164 | +23.2 | +0.142 ±0.080 | 1.841 | 4.8 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | USDJPY | M5 | 5Y | 271 | +32.4 | +0.120 ±0.054 | 1.834 | 4.8 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | USDJPY | M5 | 10Y | 543 | +29.4 | +0.054 ±0.033 | 1.395 | 6.2 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | EURJPY | M5 | 3Y | 164 | +22.0 | +0.134 ±0.075 | 1.871 | 3.9 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | EURJPY | M5 | 5Y | 271 | +29.1 | +0.107 ±0.052 | 1.766 | 3.9 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | EURJPY | M5 | 10Y | 543 | +22.3 | +0.041 ±0.032 | 1.283 | 9.0 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | GBPJPY | M5 | 3Y | 164 | +11.8 | +0.072 ±0.088 | 1.321 | 9.3 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | GBPJPY | M5 | 5Y | 271 | +19.0 | +0.070 ±0.061 | 1.365 | 9.3 |  |
| tokyo_fix_gotobi@v1 | hold_bars=3 | GBPJPY | M5 | 10Y | 543 | +8.6 | +0.016 ±0.039 | 1.081 | 15.0 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | USDJPY | M5 | 3Y | 164 | +27.0 | +0.164 ±0.087 | 1.893 | 3.8 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | USDJPY | M5 | 5Y | 271 | +40.5 | +0.149 ±0.060 | 1.955 | 3.8 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | USDJPY | M5 | 10Y | 543 | +39.6 | +0.073 ±0.036 | 1.498 | 5.2 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | EURJPY | M5 | 3Y | 164 | +25.9 | +0.158 ±0.080 | 1.966 | 3.6 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | EURJPY | M5 | 5Y | 271 | +36.4 | +0.134 ±0.056 | 1.915 | 3.6 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.035 | 1.369 | 7.8 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | GBPJPY | M5 | 3Y | 164 | +17.1 | +0.104 ±0.092 | 1.469 | 7.9 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | GBPJPY | M5 | 5Y | 271 | +28.7 | +0.106 ±0.065 | 1.556 | 7.9 |  |
| tokyo_fix_gotobi@v1 | hold_bars=4 | GBPJPY | M5 | 10Y | 543 | +21.5 | +0.040 ±0.042 | 1.199 | 12.1 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | hold_bars=6 | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | hold_bars=8 | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
