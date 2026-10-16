# JOB tokyo-fix-wide-stop-sweep | sweep | tokyo_fix_gotobi@v5 | 2026-10-16 07:16 UTC | 36 runs in 122s
Q: Does tokyo_fix_gotobi@v5's edge at equal swing keep rising with a 40, 50 or 60-pip stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | 3Y | 492 | +64.0 | +0.130 ±0.034 | screen ✓ |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | 5Y | 813 | +94.6 | +0.116 ±0.024 | screen ✓ |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | 10Y | 1629 | +95.4 | +0.059 ±0.015 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=40 | 3Y | 492 | +48.8 | +0.099 ±0.026 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=40 | 5Y | 813 | +71.5 | +0.088 ±0.018 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=40 | 10Y | 1629 | +71.6 | +0.044 ±0.012 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=50 | 3Y | 492 | +40.2 | +0.082 ±0.021 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=50 | 5Y | 813 | +58.5 | +0.072 ±0.015 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=50 | 10Y | 1629 | +58.3 | +0.036 ±0.009 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=60 | 3Y | 492 | +34.9 | +0.071 ±0.017 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=60 | 5Y | 813 | +50.2 | +0.062 ±0.012 | screen ✓ |
| tokyo_fix_gotobi@v5 | stop_pips=60 | 10Y | 1629 | +50.2 | +0.031 ±0.008 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | USDJPY | M5 | 3Y | 164 | +25.0 | +0.152 ±0.060 | 2.392 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | EURJPY | M5 | 3Y | 164 | +21.0 | +0.128 ±0.054 | 2.327 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | GBPJPY | M5 | 3Y | 164 | +18.0 | +0.109 ±0.062 | 1.867 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base (stop_pips=30) | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | USDJPY | M5 | 3Y | 164 | +19.9 | +0.121 ±0.045 | 2.542 | 2.4 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | USDJPY | M5 | 5Y | 271 | +29.3 | +0.108 ±0.031 | 2.563 | 2.4 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | USDJPY | M5 | 10Y | 543 | +31.7 | +0.058 ±0.019 | 1.838 | 3.6 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | EURJPY | M5 | 3Y | 164 | +15.5 | +0.094 ±0.041 | 2.269 | 2.0 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | EURJPY | M5 | 5Y | 271 | +22.8 | +0.084 ±0.030 | 2.242 | 2.0 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | EURJPY | M5 | 10Y | 543 | +22.6 | +0.042 ±0.019 | 1.551 | 3.9 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | GBPJPY | M5 | 3Y | 164 | +13.4 | +0.082 ±0.048 | 1.852 | 2.3 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | GBPJPY | M5 | 5Y | 271 | +19.4 | +0.071 ±0.035 | 1.779 | 2.3 |  |
| tokyo_fix_gotobi@v5 | stop_pips=40 | GBPJPY | M5 | 10Y | 543 | +17.4 | +0.032 ±0.023 | 1.32 | 6.9 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | USDJPY | M5 | 3Y | 164 | +15.9 | +0.097 ±0.036 | 2.537 | 1.9 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | USDJPY | M5 | 5Y | 271 | +23.4 | +0.086 ±0.025 | 2.558 | 1.9 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | USDJPY | M5 | 10Y | 543 | +25.7 | +0.047 ±0.015 | 1.859 | 2.5 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | EURJPY | M5 | 3Y | 164 | +13.8 | +0.084 ±0.032 | 2.545 | 1.6 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | EURJPY | M5 | 5Y | 271 | +19.7 | +0.073 ±0.023 | 2.436 | 1.6 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | EURJPY | M5 | 10Y | 543 | +19.5 | +0.036 ±0.015 | 1.613 | 3.1 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | GBPJPY | M5 | 3Y | 164 | +10.5 | +0.064 ±0.039 | 1.826 | 1.8 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | GBPJPY | M5 | 5Y | 271 | +15.4 | +0.057 ±0.028 | 1.766 | 1.8 |  |
| tokyo_fix_gotobi@v5 | stop_pips=50 | GBPJPY | M5 | 10Y | 543 | +13.2 | +0.024 ±0.018 | 1.297 | 5.9 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | USDJPY | M5 | 3Y | 164 | +13.3 | +0.081 ±0.030 | 2.539 | 1.6 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | USDJPY | M5 | 5Y | 271 | +19.5 | +0.072 ±0.021 | 2.559 | 1.6 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | USDJPY | M5 | 10Y | 543 | +21.4 | +0.039 ±0.012 | 1.859 | 2.1 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | EURJPY | M5 | 3Y | 164 | +11.5 | +0.070 ±0.027 | 2.551 | 1.3 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | EURJPY | M5 | 5Y | 271 | +16.4 | +0.061 ±0.019 | 2.438 | 1.3 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | EURJPY | M5 | 10Y | 543 | +16.2 | +0.030 ±0.012 | 1.613 | 2.6 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | GBPJPY | M5 | 3Y | 164 | +10.2 | +0.062 ±0.031 | 2.039 | 1.5 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | GBPJPY | M5 | 5Y | 271 | +14.2 | +0.052 ±0.023 | 1.894 | 1.5 |  |
| tokyo_fix_gotobi@v5 | stop_pips=60 | GBPJPY | M5 | 10Y | 543 | +12.6 | +0.023 ±0.015 | 1.352 | 4.8 |  |
