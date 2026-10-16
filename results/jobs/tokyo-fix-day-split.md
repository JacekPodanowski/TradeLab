# JOB tokyo-fix-day-split | filter | tokyo_fix_gotobi@v1 | 2026-10-16 07:13 UTC | 45 runs in 167s
Q: Do tokyo_fix_gotobi's big settlement days (the 25th, the month end) carry the edge, or do all gotobi days earn?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | 3Y | 492 | +87.9 | +0.179 ±0.051 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |
| tokyo_fix_gotobi@v1 | +big_day | 3Y | 180 | +22.4 | +0.124 ±0.088 | screen ✓ |
| tokyo_fix_gotobi@v1 | +big_day | 5Y | 297 | +46.9 | +0.158 ±0.059 | screen ✓ |
| tokyo_fix_gotobi@v1 | +big_day | 10Y | 594 | +29.6 | +0.050 ±0.039 | screen ✓ |
| tokyo_fix_gotobi@v1 | -big_day | 3Y | 312 | +65.5 | +0.210 ±0.063 | screen ✓ |
| tokyo_fix_gotobi@v1 | -big_day | 5Y | 516 | +87.9 | +0.170 ±0.046 | screen ✓ |
| tokyo_fix_gotobi@v1 | -big_day | 10Y | 1035 | +96.9 | +0.094 ±0.029 | screen ✓ |
| tokyo_fix_gotobi@v1 | +early_month | 3Y | 162 | +20.9 | +0.129 ±0.083 | screen ✓ |
| tokyo_fix_gotobi@v1 | +early_month | 5Y | 258 | +25.9 | +0.100 ±0.061 | screen ✓ |
| tokyo_fix_gotobi@v1 | +early_month | 10Y | 516 | +17.2 | +0.033 ±0.039 | screen ✓ |
| tokyo_fix_gotobi@v1 | -early_month | 3Y | 330 | +67.1 | +0.203 ±0.065 | screen ✓ |
| tokyo_fix_gotobi@v1 | -early_month | 5Y | 555 | +109.0 | +0.196 ±0.045 | screen ✓ |
| tokyo_fix_gotobi@v1 | -early_month | 10Y | 1113 | +109.2 | +0.098 ±0.029 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | +big_day | USDJPY | M5 | 3Y | 60 | +11.2 | +0.187 ±0.152 | 1.924 | 2.2 | n<100 |
| tokyo_fix_gotobi@v1 | +big_day | USDJPY | M5 | 5Y | 99 | +21.0 | +0.212 ±0.101 | 2.469 | 2.2 | n<100 |
| tokyo_fix_gotobi@v1 | +big_day | USDJPY | M5 | 10Y | 198 | +18.1 | +0.091 ±0.063 | 1.562 | 5.0 |  |
| tokyo_fix_gotobi@v1 | +big_day | EURJPY | M5 | 3Y | 60 | +8.8 | +0.147 ±0.137 | 1.868 | 2.8 | n<100 |
| tokyo_fix_gotobi@v1 | +big_day | EURJPY | M5 | 5Y | 99 | +16.7 | +0.168 ±0.092 | 2.362 | 2.8 | n<100 |
| tokyo_fix_gotobi@v1 | +big_day | EURJPY | M5 | 10Y | 198 | +11.2 | +0.057 ±0.063 | 1.327 | 6.5 |  |
| tokyo_fix_gotobi@v1 | +big_day | GBPJPY | M5 | 3Y | 60 | +2.4 | +0.039 ±0.169 | 1.144 | 6.9 | n<100 |
| tokyo_fix_gotobi@v1 | +big_day | GBPJPY | M5 | 5Y | 99 | +9.3 | +0.094 ±0.114 | 1.45 | 6.9 | n<100 |
| tokyo_fix_gotobi@v1 | +big_day | GBPJPY | M5 | 10Y | 198 | +0.2 | +0.001 ±0.076 | 1.005 | 11.6 |  |
| tokyo_fix_gotobi@v1 | -big_day | USDJPY | M5 | 3Y | 104 | +23.9 | +0.230 ±0.114 | 2.413 | 2.6 |  |
| tokyo_fix_gotobi@v1 | -big_day | USDJPY | M5 | 5Y | 172 | +32.0 | +0.186 ±0.082 | 2.164 | 2.6 |  |
| tokyo_fix_gotobi@v1 | -big_day | USDJPY | M5 | 10Y | 345 | +37.8 | +0.109 ±0.048 | 1.77 | 3.1 |  |
| tokyo_fix_gotobi@v1 | -big_day | EURJPY | M5 | 3Y | 104 | +21.7 | +0.209 ±0.100 | 2.498 | 2.4 |  |
| tokyo_fix_gotobi@v1 | -big_day | EURJPY | M5 | 5Y | 172 | +28.9 | +0.168 ±0.073 | 2.179 | 2.4 |  |
| tokyo_fix_gotobi@v1 | -big_day | EURJPY | M5 | 10Y | 345 | +30.4 | +0.088 ±0.046 | 1.604 | 3.4 |  |
| tokyo_fix_gotobi@v1 | -big_day | GBPJPY | M5 | 3Y | 104 | +19.9 | +0.191 ±0.113 | 2.077 | 3.7 |  |
| tokyo_fix_gotobi@v1 | -big_day | GBPJPY | M5 | 5Y | 172 | +27.0 | +0.157 ±0.083 | 1.88 | 3.7 |  |
| tokyo_fix_gotobi@v1 | -big_day | GBPJPY | M5 | 10Y | 345 | +28.7 | +0.083 ±0.055 | 1.436 | 5.3 |  |
| tokyo_fix_gotobi@v1 | +early_month | USDJPY | M5 | 3Y | 54 | +8.6 | +0.159 ±0.147 | 1.943 | 1.7 | n<100 |
| tokyo_fix_gotobi@v1 | +early_month | USDJPY | M5 | 5Y | 86 | +12.5 | +0.146 ±0.107 | 1.924 | 1.8 | n<100 |
| tokyo_fix_gotobi@v1 | +early_month | USDJPY | M5 | 10Y | 172 | +10.6 | +0.062 ±0.063 | 1.411 | 4.4 |  |
| tokyo_fix_gotobi@v1 | +early_month | EURJPY | M5 | 3Y | 54 | +7.3 | +0.135 ±0.132 | 1.888 | 1.7 | n<100 |
| tokyo_fix_gotobi@v1 | +early_month | EURJPY | M5 | 5Y | 86 | +8.9 | +0.103 ±0.096 | 1.697 | 1.7 | n<100 |
| tokyo_fix_gotobi@v1 | +early_month | EURJPY | M5 | 10Y | 172 | +4.9 | +0.029 ±0.061 | 1.18 | 5.4 |  |
| tokyo_fix_gotobi@v1 | +early_month | GBPJPY | M5 | 3Y | 54 | +5.0 | +0.092 ±0.152 | 1.447 | 2.5 | n<100 |
| tokyo_fix_gotobi@v1 | +early_month | GBPJPY | M5 | 5Y | 86 | +4.5 | +0.052 ±0.115 | 1.245 | 3.5 | n<100 |
| tokyo_fix_gotobi@v1 | +early_month | GBPJPY | M5 | 10Y | 172 | +1.7 | +0.010 ±0.076 | 1.046 | 7.8 |  |
| tokyo_fix_gotobi@v1 | -early_month | USDJPY | M5 | 3Y | 110 | +26.6 | +0.241 ±0.115 | 2.33 | 2.9 |  |
| tokyo_fix_gotobi@v1 | -early_month | USDJPY | M5 | 5Y | 185 | +40.5 | +0.219 ±0.079 | 2.433 | 2.9 |  |
| tokyo_fix_gotobi@v1 | -early_month | USDJPY | M5 | 10Y | 371 | +45.3 | +0.122 ±0.048 | 1.816 | 4.8 |  |
| tokyo_fix_gotobi@v1 | -early_month | EURJPY | M5 | 3Y | 110 | +23.2 | +0.211 ±0.101 | 2.414 | 2.5 |  |
| tokyo_fix_gotobi@v1 | -early_month | EURJPY | M5 | 5Y | 185 | +36.7 | +0.198 ±0.071 | 2.527 | 2.5 |  |
| tokyo_fix_gotobi@v1 | -early_month | EURJPY | M5 | 10Y | 371 | +36.7 | +0.099 ±0.046 | 1.641 | 6.1 |  |
| tokyo_fix_gotobi@v1 | -early_month | GBPJPY | M5 | 3Y | 110 | +17.3 | +0.157 ±0.121 | 1.725 | 5.9 |  |
| tokyo_fix_gotobi@v1 | -early_month | GBPJPY | M5 | 5Y | 185 | +31.8 | +0.172 ±0.083 | 1.964 | 5.9 |  |
| tokyo_fix_gotobi@v1 | -early_month | GBPJPY | M5 | 10Y | 371 | +27.3 | +0.073 ±0.055 | 1.353 | 11.9 |  |
