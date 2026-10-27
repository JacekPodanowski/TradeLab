# JOB auto-news-index_orb-v5 | filter | index_orb@v5 | 2026-10-27 14:48 UTC | 10 runs in 134s
Q: Does index_orb@v5 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| index_orb@v5 | base | 5Y | 628 | +120.3 | +0.192 ±0.143 | +2.19 | screen ✓ |
| index_orb@v5 | base | 10Y | 1116 | +247.6 | +0.222 ±0.114 | +3.21 | screen ✓ |
| index_orb@v5 | +no_holiday_day | 5Y | 625 | +123.4 | +0.197 ±0.144 | +2.25 | screen ✓ |
| index_orb@v5 | +no_holiday_day | 10Y | 1111 | +251.9 | +0.227 ±0.114 | +3.27 | screen ✓ |
| index_orb@v5 | -no_holiday_day | 5Y | 3 | -3.1 | -1.021 ±0.006 | -1.73 | n<100 |
| index_orb@v5 | -no_holiday_day | 10Y | 5 | -4.4 | -0.873 ±0.287 | -2.08 | n<100 |
| index_orb@v5 | +no_opex_day | 5Y | 600 | +93.0 | +0.155 ±0.144 | +1.77 | screen ✓ |
| index_orb@v5 | +no_opex_day | 10Y | 1068 | +221.7 | +0.208 ±0.116 | +2.95 | screen ✓ |
| index_orb@v5 | -no_opex_day | 5Y | 28 | +27.3 | +0.976 ±0.914 | +1.70 | n<100 |
| index_orb@v5 | -no_opex_day | 10Y | 48 | +25.8 | +0.538 ±0.602 | +1.45 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v5 | base | NAS100 | M5 | 5Y | 628 | +120.3 | +0.192 ±0.143 | 1.273 | 23.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 10Y | 1116 | +247.6 | +0.222 ±0.114 | 1.313 | 29.3 |  |
| index_orb@v5 | +no_holiday_day | NAS100 | M5 | 5Y | 625 | +123.4 | +0.197 ±0.144 | 1.282 | 23.5 |  |
| index_orb@v5 | +no_holiday_day | NAS100 | M5 | 10Y | 1111 | +251.9 | +0.227 ±0.114 | 1.32 | 29.3 |  |
| index_orb@v5 | -no_holiday_day | NAS100 | M5 | 5Y | 3 | -3.1 | -1.021 ±0.006 | 0.0 | 3.1 | n<100 |
| index_orb@v5 | -no_holiday_day | NAS100 | M5 | 10Y | 5 | -4.4 | -0.873 ±0.287 | 0.0 | 4.4 | n<100 |
| index_orb@v5 | +no_opex_day | NAS100 | M5 | 5Y | 600 | +93.0 | +0.155 ±0.144 | 1.219 | 31.1 |  |
| index_orb@v5 | +no_opex_day | NAS100 | M5 | 10Y | 1068 | +221.7 | +0.208 ±0.116 | 1.292 | 31.1 |  |
| index_orb@v5 | -no_opex_day | NAS100 | M5 | 5Y | 28 | +27.3 | +0.976 ±0.914 | 2.688 | 4.1 | n<100 |
| index_orb@v5 | -no_opex_day | NAS100 | M5 | 10Y | 48 | +25.8 | +0.538 ±0.602 | 1.84 | 7.9 | n<100 |
