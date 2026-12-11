# JOB auto-news-xauusd_friday_drift_long-v1 | filter | xauusd_friday_drift_long@v1 | 2026-11-08 03:58 UTC | 10 runs in 24s
Q: Does xauusd_friday_drift_long@v1 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | 5Y | 253 | +53.9 | +0.213 ±0.259 | +1.35 | screen ✓ |
| xauusd_friday_drift_long@v1 | base | 10Y | 507 | +60.1 | +0.119 ±0.175 | +1.12 | screen ✓ |
| xauusd_friday_drift_long@v1 | +no_holiday_day | 5Y | 244 | +61.0 | +0.250 ±0.267 | +1.53 | screen ✓ |
| xauusd_friday_drift_long@v1 | +no_holiday_day | 10Y | 492 | +73.6 | +0.150 ±0.179 | +1.37 | screen ✓ |
| xauusd_friday_drift_long@v1 | -no_holiday_day | 5Y | 9 | -7.0 | -0.782 ±0.420 | -2.21 | n<100 |
| xauusd_friday_drift_long@v1 | -no_holiday_day | 10Y | 15 | -13.5 | -0.898 ±0.254 | -3.26 | n<100 |
| xauusd_friday_drift_long@v1 | +no_opex_day | 5Y | 253 | +53.9 | +0.213 ±0.259 | +1.35 | screen ✓ |
| xauusd_friday_drift_long@v1 | +no_opex_day | 10Y | 507 | +60.1 | +0.119 ±0.175 | +1.12 | screen ✓ |
| xauusd_friday_drift_long@v1 | -no_opex_day | 5Y | 0 | +0.0 | - | - | n<100 |
| xauusd_friday_drift_long@v1 | -no_opex_day | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 5Y | 253 | +53.9 | +0.213 ±0.259 | 1.29 | 28.3 |  |
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +60.1 | +0.119 ±0.175 | 1.157 | 44.1 |  |
| xauusd_friday_drift_long@v1 | +no_holiday_day | XAUUSD | H1 | 5Y | 244 | +61.0 | +0.250 ±0.267 | 1.343 | 27.7 |  |
| xauusd_friday_drift_long@v1 | +no_holiday_day | XAUUSD | H1 | 10Y | 492 | +73.6 | +0.150 ±0.179 | 1.2 | 36.6 |  |
| xauusd_friday_drift_long@v1 | -no_holiday_day | XAUUSD | H1 | 5Y | 9 | -7.0 | -0.782 ±0.420 | 0.152 | 7.0 | n<100 |
| xauusd_friday_drift_long@v1 | -no_holiday_day | XAUUSD | H1 | 10Y | 15 | -13.5 | -0.898 ±0.254 | 0.085 | 13.5 | n<100 |
| xauusd_friday_drift_long@v1 | +no_opex_day | XAUUSD | H1 | 5Y | 253 | +53.9 | +0.213 ±0.259 | 1.29 | 28.3 |  |
| xauusd_friday_drift_long@v1 | +no_opex_day | XAUUSD | H1 | 10Y | 507 | +60.1 | +0.119 ±0.175 | 1.157 | 44.1 |  |
| xauusd_friday_drift_long@v1 | -no_opex_day | XAUUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| xauusd_friday_drift_long@v1 | -no_opex_day | XAUUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
