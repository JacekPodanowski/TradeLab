# JOB auto-news-tokyo_fix_gotobi-v5 | filter | tokyo_fix_gotobi@v5 | 2026-10-27 15:31 UTC | 30 runs in 170s
Q: Does tokyo_fix_gotobi@v5 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | 5Y | 813 | +94.6 | +0.116 ±0.024 | +4.60 | screen ✓ |
| tokyo_fix_gotobi@v5 | base | 10Y | 1629 | +95.4 | +0.059 ±0.015 | +3.79 | screen ✓ |
| tokyo_fix_gotobi@v5 | +no_holiday_day | 5Y | 771 | +86.7 | +0.112 ±0.024 | +4.40 | screen ✓ |
| tokyo_fix_gotobi@v5 | +no_holiday_day | 10Y | 1560 | +85.4 | +0.055 ±0.015 | +3.54 | screen ✓ |
| tokyo_fix_gotobi@v5 | -no_holiday_day | 5Y | 42 | +7.9 | +0.189 ±0.130 | +1.32 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | -no_holiday_day | 10Y | 69 | +10.0 | +0.145 ±0.098 | +1.40 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +no_opex_day | 5Y | 810 | +94.3 | +0.116 ±0.024 | +4.59 | screen ✓ |
| tokyo_fix_gotobi@v5 | +no_opex_day | 10Y | 1626 | +95.1 | +0.058 ±0.015 | +3.78 | screen ✓ |
| tokyo_fix_gotobi@v5 | -no_opex_day | 5Y | 3 | +0.3 | +0.109 | +1.00 | n<100 |
| tokyo_fix_gotobi@v5 | -no_opex_day | 10Y | 3 | +0.3 | +0.109 | +1.00 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
| tokyo_fix_gotobi@v5 | +no_holiday_day | USDJPY | M5 | 5Y | 257 | +34.7 | +0.135 ±0.042 | 2.401 | 2.4 |  |
| tokyo_fix_gotobi@v5 | +no_holiday_day | USDJPY | M5 | 10Y | 520 | +37.8 | +0.073 ±0.025 | 1.771 | 4.3 |  |
| tokyo_fix_gotobi@v5 | +no_holiday_day | EURJPY | M5 | 5Y | 257 | +28.6 | +0.111 ±0.039 | 2.225 | 2.4 |  |
| tokyo_fix_gotobi@v5 | +no_holiday_day | EURJPY | M5 | 10Y | 520 | +27.5 | +0.053 ±0.025 | 1.527 | 5.0 |  |
| tokyo_fix_gotobi@v5 | +no_holiday_day | GBPJPY | M5 | 5Y | 257 | +23.4 | +0.091 ±0.046 | 1.735 | 2.4 |  |
| tokyo_fix_gotobi@v5 | +no_holiday_day | GBPJPY | M5 | 10Y | 520 | +20.2 | +0.039 ±0.030 | 1.29 | 8.1 |  |
| tokyo_fix_gotobi@v5 | -no_holiday_day | USDJPY | M5 | 5Y | 14 | +2.6 | +0.186 ±0.242 | 3.094 | 0.8 | n<100 |
| tokyo_fix_gotobi@v5 | -no_holiday_day | USDJPY | M5 | 10Y | 23 | +3.1 | +0.133 ±0.159 | 2.496 | 0.8 | n<100 |
| tokyo_fix_gotobi@v5 | -no_holiday_day | EURJPY | M5 | 5Y | 14 | +2.5 | +0.179 ±0.201 | 5.733 | 0.5 | n<100 |
| tokyo_fix_gotobi@v5 | -no_holiday_day | EURJPY | M5 | 10Y | 23 | +3.4 | +0.146 ±0.154 | 3.013 | 0.6 | n<100 |
| tokyo_fix_gotobi@v5 | -no_holiday_day | GBPJPY | M5 | 5Y | 14 | +2.8 | +0.202 ±0.248 | 4.733 | 0.4 | n<100 |
| tokyo_fix_gotobi@v5 | -no_holiday_day | GBPJPY | M5 | 10Y | 23 | +3.6 | +0.157 ±0.199 | 2.568 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +no_opex_day | USDJPY | M5 | 5Y | 270 | +37.3 | +0.138 ±0.042 | 2.437 | 2.8 |  |
| tokyo_fix_gotobi@v5 | +no_opex_day | USDJPY | M5 | 10Y | 542 | +40.8 | +0.075 ±0.025 | 1.801 | 4.4 |  |
| tokyo_fix_gotobi@v5 | +no_opex_day | EURJPY | M5 | 5Y | 270 | +31.0 | +0.115 ±0.039 | 2.299 | 2.7 |  |
| tokyo_fix_gotobi@v5 | +no_opex_day | EURJPY | M5 | 10Y | 542 | +30.7 | +0.057 ±0.025 | 1.572 | 5.2 |  |
| tokyo_fix_gotobi@v5 | +no_opex_day | GBPJPY | M5 | 5Y | 270 | +26.0 | +0.096 ±0.045 | 1.796 | 2.8 |  |
| tokyo_fix_gotobi@v5 | +no_opex_day | GBPJPY | M5 | 10Y | 542 | +23.5 | +0.043 ±0.030 | 1.327 | 8.5 |  |
| tokyo_fix_gotobi@v5 | -no_opex_day | USDJPY | M5 | 5Y | 1 | -0.0 | -0.032 | 0.0 | 0.0 | n<100 |
| tokyo_fix_gotobi@v5 | -no_opex_day | USDJPY | M5 | 10Y | 1 | -0.0 | -0.032 | 0.0 | 0.0 | n<100 |
| tokyo_fix_gotobi@v5 | -no_opex_day | EURJPY | M5 | 5Y | 1 | +0.1 | +0.090 | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v5 | -no_opex_day | EURJPY | M5 | 10Y | 1 | +0.1 | +0.090 | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v5 | -no_opex_day | GBPJPY | M5 | 5Y | 1 | +0.3 | +0.269 | - | 0.0 | n<100 |
| tokyo_fix_gotobi@v5 | -no_opex_day | GBPJPY | M5 | 10Y | 1 | +0.3 | +0.269 | - | 0.0 | n<100 |
