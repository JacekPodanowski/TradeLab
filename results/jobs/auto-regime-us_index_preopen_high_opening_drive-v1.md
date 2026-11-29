# JOB auto-regime-us_index_preopen_high_opening_drive-v1 | filter | us_index_preopen_high_opening_drive@v1 | 2026-11-12 21:05 UTC | 18 runs in 150s
Q: Does us_index_preopen_high_opening_drive@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | 5Y | 473 | +80.8 | +0.171 ±0.122 | +2.29 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | base | 10Y | 1032 | +77.5 | +0.075 ±0.067 | +1.85 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +vol_calm | 5Y | 63 | +26.5 | +0.420 ±0.339 | +1.99 | n<100 screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +vol_calm | 10Y | 169 | +27.7 | +0.164 ±0.166 | +1.62 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -vol_calm | 5Y | 425 | +57.5 | +0.135 ±0.129 | +1.73 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -vol_calm | 10Y | 904 | +57.7 | +0.064 ±0.071 | +1.48 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +vol_expanding | 5Y | 256 | +30.5 | +0.119 ±0.166 | +1.18 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +vol_expanding | 10Y | 495 | +26.9 | +0.054 ±0.098 | +0.91 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -vol_expanding | 5Y | 240 | +55.3 | +0.230 ±0.171 | +2.20 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -vol_expanding | 10Y | 585 | +54.6 | +0.093 ±0.087 | +1.76 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +d1_uptrend | 5Y | 364 | +56.4 | +0.155 ±0.137 | +1.86 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +d1_uptrend | 10Y | 786 | +63.2 | +0.080 ±0.077 | +1.72 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -d1_uptrend | 5Y | 110 | +26.4 | +0.240 ±0.268 | +1.47 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -d1_uptrend | 10Y | 149 | +25.2 | +0.169 ±0.217 | +1.28 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +d1_mom12_with | 5Y | 375 | +71.6 | +0.191 ±0.137 | +2.28 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +d1_mom12_with | 10Y | 788 | +72.6 | +0.092 ±0.079 | +1.92 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -d1_mom12_with | 5Y | 98 | +9.2 | +0.094 ±0.271 | +0.57 | n<100 |
| us_index_preopen_high_opening_drive@v1 | -d1_mom12_with | 10Y | 115 | +18.6 | +0.162 ±0.249 | +1.07 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 5Y | 473 | +80.8 | +0.171 ±0.122 | 1.277 | 11.1 |  |
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 10Y | 1032 | +77.5 | +0.075 ±0.067 | 1.155 | 29.5 |  |
| us_index_preopen_high_opening_drive@v1 | +vol_calm | NAS100 | M15 | 5Y | 63 | +26.5 | +0.420 ±0.339 | 1.856 | 6.1 | n<100 |
| us_index_preopen_high_opening_drive@v1 | +vol_calm | NAS100 | M15 | 10Y | 169 | +27.7 | +0.164 ±0.166 | 1.382 | 11.0 |  |
| us_index_preopen_high_opening_drive@v1 | -vol_calm | NAS100 | M15 | 5Y | 425 | +57.5 | +0.135 ±0.129 | 1.213 | 13.9 |  |
| us_index_preopen_high_opening_drive@v1 | -vol_calm | NAS100 | M15 | 10Y | 904 | +57.7 | +0.064 ±0.071 | 1.131 | 28.8 |  |
| us_index_preopen_high_opening_drive@v1 | +vol_expanding | NAS100 | M15 | 5Y | 256 | +30.5 | +0.119 ±0.166 | 1.185 | 19.4 |  |
| us_index_preopen_high_opening_drive@v1 | +vol_expanding | NAS100 | M15 | 10Y | 495 | +26.9 | +0.054 ±0.098 | 1.107 | 21.2 |  |
| us_index_preopen_high_opening_drive@v1 | -vol_expanding | NAS100 | M15 | 5Y | 240 | +55.3 | +0.230 ±0.171 | 1.396 | 7.3 |  |
| us_index_preopen_high_opening_drive@v1 | -vol_expanding | NAS100 | M15 | 10Y | 585 | +54.6 | +0.093 ±0.087 | 1.205 | 23.6 |  |
| us_index_preopen_high_opening_drive@v1 | +d1_uptrend | NAS100 | M15 | 5Y | 364 | +56.4 | +0.155 ±0.137 | 1.254 | 12.4 |  |
| us_index_preopen_high_opening_drive@v1 | +d1_uptrend | NAS100 | M15 | 10Y | 786 | +63.2 | +0.080 ±0.077 | 1.164 | 14.1 |  |
| us_index_preopen_high_opening_drive@v1 | -d1_uptrend | NAS100 | M15 | 5Y | 110 | +26.4 | +0.240 ±0.268 | 1.379 | 7.7 |  |
| us_index_preopen_high_opening_drive@v1 | -d1_uptrend | NAS100 | M15 | 10Y | 149 | +25.2 | +0.169 ±0.217 | 1.276 | 11.8 |  |
| us_index_preopen_high_opening_drive@v1 | +d1_mom12_with | NAS100 | M15 | 5Y | 375 | +71.6 | +0.191 ±0.137 | 1.317 | 11.1 |  |
| us_index_preopen_high_opening_drive@v1 | +d1_mom12_with | NAS100 | M15 | 10Y | 788 | +72.6 | +0.092 ±0.079 | 1.183 | 17.1 |  |
| us_index_preopen_high_opening_drive@v1 | -d1_mom12_with | NAS100 | M15 | 5Y | 98 | +9.2 | +0.094 ±0.271 | 1.14 | 7.7 | n<100 |
| us_index_preopen_high_opening_drive@v1 | -d1_mom12_with | NAS100 | M15 | 10Y | 115 | +18.6 | +0.162 ±0.249 | 1.258 | 7.7 |  |
