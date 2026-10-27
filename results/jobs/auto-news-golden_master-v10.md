# JOB auto-news-golden_master-v10 | filter | golden_master@v10 | 2026-10-27 14:44 UTC | 10 runs in 89s
Q: Does golden_master@v10 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | +no_holiday_day | 5Y | 176 | +64.6 | +0.367 ±0.236 | +2.48 | screen ✓ |
| golden_master@v10 | +no_holiday_day | 10Y | 301 | +57.4 | +0.191 ±0.174 | +1.77 | screen ✓ |
| golden_master@v10 | -no_holiday_day | 5Y | 7 | +1.6 | +0.232 ±1.215 | +0.34 | n<100 |
| golden_master@v10 | -no_holiday_day | 10Y | 11 | +1.7 | +0.155 ±1.005 | +0.26 | n<100 |
| golden_master@v10 | +no_opex_day | 5Y | 178 | +70.5 | +0.396 ±0.236 | +2.68 | screen ✓ |
| golden_master@v10 | +no_opex_day | 10Y | 303 | +62.6 | +0.206 ±0.173 | +1.92 | screen ✓ |
| golden_master@v10 | -no_opex_day | 5Y | 7 | -6.3 | -0.898 ±0.232 | -2.47 | n<100 |
| golden_master@v10 | -no_opex_day | 10Y | 10 | -9.2 | -0.916 ±0.615 | -2.00 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | +no_holiday_day | XAUUSD | H1 | 5Y | 176 | +64.6 | +0.367 ±0.236 | 1.643 | 7.6 |  |
| golden_master@v10 | +no_holiday_day | XAUUSD | H1 | 10Y | 301 | +57.4 | +0.191 ±0.174 | 1.306 | 32.4 |  |
| golden_master@v10 | -no_holiday_day | XAUUSD | H1 | 5Y | 7 | +1.6 | +0.232 ±1.215 | 1.38 | 2.2 | n<100 |
| golden_master@v10 | -no_holiday_day | XAUUSD | H1 | 10Y | 11 | +1.7 | +0.155 ±1.005 | 1.216 | 3.2 | n<100 |
| golden_master@v10 | +no_opex_day | XAUUSD | H1 | 5Y | 178 | +70.5 | +0.396 ±0.236 | 1.701 | 8.2 |  |
| golden_master@v10 | +no_opex_day | XAUUSD | H1 | 10Y | 303 | +62.6 | +0.206 ±0.173 | 1.335 | 34.9 |  |
| golden_master@v10 | -no_opex_day | XAUUSD | H1 | 5Y | 7 | -6.3 | -0.898 ±0.232 | 0.0 | 6.3 | n<100 |
| golden_master@v10 | -no_opex_day | XAUUSD | H1 | 10Y | 10 | -9.2 | -0.916 ±0.615 | 0.144 | 9.2 | n<100 |
