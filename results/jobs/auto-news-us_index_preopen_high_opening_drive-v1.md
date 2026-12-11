# JOB auto-news-us_index_preopen_high_opening_drive-v1 | filter | us_index_preopen_high_opening_drive@v1 | 2026-11-12 20:57 UTC | 10 runs in 29s
Q: Does us_index_preopen_high_opening_drive@v1 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | 5Y | 473 | +80.8 | +0.171 ±0.122 | +2.29 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | base | 10Y | 1032 | +77.5 | +0.075 ±0.067 | +1.85 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +no_holiday_day | 5Y | 460 | +87.1 | +0.189 ±0.125 | +2.48 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +no_holiday_day | 10Y | 1013 | +83.8 | +0.083 ±0.068 | +2.00 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -no_holiday_day | 5Y | 13 | -6.3 | -0.484 ±0.201 | -2.72 | n<100 |
| us_index_preopen_high_opening_drive@v1 | -no_holiday_day | 10Y | 19 | -6.3 | -0.330 ±0.161 | -2.71 | n<100 |
| us_index_preopen_high_opening_drive@v1 | +no_opex_day | 5Y | 458 | +85.4 | +0.186 ±0.124 | +2.45 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | +no_opex_day | 10Y | 1006 | +85.8 | +0.085 ±0.068 | +2.07 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | -no_opex_day | 5Y | 15 | -4.5 | -0.302 ±0.627 | -0.80 | n<100 |
| us_index_preopen_high_opening_drive@v1 | -no_opex_day | 10Y | 26 | -8.3 | -0.321 ±0.376 | -1.38 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 5Y | 473 | +80.8 | +0.171 ±0.122 | 1.277 | 11.1 |  |
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 10Y | 1032 | +77.5 | +0.075 ±0.067 | 1.155 | 29.5 |  |
| us_index_preopen_high_opening_drive@v1 | +no_holiday_day | NAS100 | M15 | 5Y | 460 | +87.1 | +0.189 ±0.125 | 1.306 | 11.1 |  |
| us_index_preopen_high_opening_drive@v1 | +no_holiday_day | NAS100 | M15 | 10Y | 1013 | +83.8 | +0.083 ±0.068 | 1.17 | 29.5 |  |
| us_index_preopen_high_opening_drive@v1 | -no_holiday_day | NAS100 | M15 | 5Y | 13 | -6.3 | -0.484 ±0.201 | 0.044 | 6.3 | n<100 |
| us_index_preopen_high_opening_drive@v1 | -no_holiday_day | NAS100 | M15 | 10Y | 19 | -6.3 | -0.330 ±0.161 | 0.052 | 6.3 | n<100 |
| us_index_preopen_high_opening_drive@v1 | +no_opex_day | NAS100 | M15 | 5Y | 458 | +85.4 | +0.186 ±0.124 | 1.305 | 11.0 |  |
| us_index_preopen_high_opening_drive@v1 | +no_opex_day | NAS100 | M15 | 10Y | 1006 | +85.8 | +0.085 ±0.068 | 1.178 | 27.1 |  |
| us_index_preopen_high_opening_drive@v1 | -no_opex_day | NAS100 | M15 | 5Y | 15 | -4.5 | -0.302 ±0.627 | 0.626 | 8.3 | n<100 |
| us_index_preopen_high_opening_drive@v1 | -no_opex_day | NAS100 | M15 | 10Y | 26 | -8.3 | -0.321 ±0.376 | 0.516 | 8.5 | n<100 |
