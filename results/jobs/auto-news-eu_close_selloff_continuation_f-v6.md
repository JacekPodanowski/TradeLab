# JOB auto-news-eu_close_selloff_continuation_f-v6 | filter | eu_close_selloff_continuation_f@v6 | 2026-10-27 14:37 UTC | 20 runs in 112s
Q: Does eu_close_selloff_continuation_f@v6 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | 5Y | 258 | +25.5 | +0.099 ±0.114 | +1.21 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | base | 10Y | 438 | +67.9 | +0.155 ±0.090 | +2.42 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +no_holiday_day | 5Y | 258 | +25.5 | +0.099 ±0.114 | +1.21 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +no_holiday_day | 10Y | 438 | +67.9 | +0.155 ±0.090 | +2.42 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -no_holiday_day | 5Y | 0 | +0.0 | - | - | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_holiday_day | 10Y | 0 | +0.0 | - | - | n<100 |
| eu_close_selloff_continuation_f@v6 | +no_opex_day | 5Y | 248 | +23.0 | +0.093 ±0.116 | +1.10 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +no_opex_day | 10Y | 423 | +63.4 | +0.150 ±0.091 | +2.31 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -no_opex_day | 5Y | 10 | +2.5 | +0.252 ±0.622 | +0.68 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_opex_day | 10Y | 15 | +4.4 | +0.294 ±0.532 | +0.79 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 5Y | 180 | +10.6 | +0.059 ±0.133 | 1.131 | 7.2 |  |
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 10Y | 306 | +36.0 | +0.118 ±0.106 | 1.269 | 8.8 |  |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 5Y | 78 | +14.9 | +0.191 ±0.215 | 1.456 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 10Y | 132 | +31.9 | +0.241 ±0.169 | 1.582 | 5.1 |  |
| eu_close_selloff_continuation_f@v6 | +no_holiday_day | NAS100 | M15 | 5Y | 180 | +10.6 | +0.059 ±0.133 | 1.131 | 7.2 |  |
| eu_close_selloff_continuation_f@v6 | +no_holiday_day | NAS100 | M15 | 10Y | 306 | +36.0 | +0.118 ±0.106 | 1.269 | 8.8 |  |
| eu_close_selloff_continuation_f@v6 | +no_holiday_day | US500 | M15 | 5Y | 78 | +14.9 | +0.191 ±0.215 | 1.456 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | +no_holiday_day | US500 | M15 | 10Y | 132 | +31.9 | +0.241 ±0.169 | 1.582 | 5.1 |  |
| eu_close_selloff_continuation_f@v6 | -no_holiday_day | NAS100 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_holiday_day | NAS100 | M15 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_holiday_day | US500 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_holiday_day | US500 | M15 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | +no_opex_day | NAS100 | M15 | 5Y | 173 | +8.6 | +0.050 ±0.136 | 1.109 | 7.2 |  |
| eu_close_selloff_continuation_f@v6 | +no_opex_day | NAS100 | M15 | 10Y | 295 | +34.0 | +0.115 ±0.108 | 1.263 | 7.8 |  |
| eu_close_selloff_continuation_f@v6 | +no_opex_day | US500 | M15 | 5Y | 75 | +14.4 | +0.192 ±0.219 | 1.462 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | +no_opex_day | US500 | M15 | 10Y | 128 | +29.4 | +0.230 ±0.171 | 1.552 | 4.4 |  |
| eu_close_selloff_continuation_f@v6 | -no_opex_day | NAS100 | M15 | 5Y | 7 | +2.0 | +0.291 ±0.721 | 1.846 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_opex_day | NAS100 | M15 | 10Y | 11 | +2.0 | +0.181 ±0.593 | 1.447 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_opex_day | US500 | M15 | 5Y | 3 | +0.5 | +0.159 ±1.468 | 1.334 | 1.4 | n<100 |
| eu_close_selloff_continuation_f@v6 | -no_opex_day | US500 | M15 | 10Y | 4 | +2.4 | +0.605 ±1.271 | 2.689 | 1.4 | n<100 |
