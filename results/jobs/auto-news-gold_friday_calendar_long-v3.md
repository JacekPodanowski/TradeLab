# JOB auto-news-gold_friday_calendar_long-v3 | filter | gold_friday_calendar_long@v3 | 2026-10-28 09:32 UTC | 10 runs in 41s
Q: Does gold_friday_calendar_long@v3 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | 5Y | 184 | +20.1 | +0.109 ±0.093 | +1.92 | screen ✓ |
| gold_friday_calendar_long@v3 | base | 10Y | 358 | +31.0 | +0.087 ±0.062 | +2.28 | screen ✓ |
| gold_friday_calendar_long@v3 | +no_holiday_day | 5Y | 181 | +17.7 | +0.098 ±0.093 | +1.72 | screen ✓ |
| gold_friday_calendar_long@v3 | +no_holiday_day | 10Y | 354 | +29.6 | +0.084 ±0.062 | +2.20 | screen ✓ |
| gold_friday_calendar_long@v3 | -no_holiday_day | 5Y | 3 | +2.4 | +0.816 ±0.828 | +1.31 | n<100 |
| gold_friday_calendar_long@v3 | -no_holiday_day | 10Y | 4 | +1.4 | +0.359 ±0.952 | +0.68 | n<100 |
| gold_friday_calendar_long@v3 | +no_opex_day | 5Y | 182 | +19.7 | +0.108 ±0.094 | +1.89 | screen ✓ |
| gold_friday_calendar_long@v3 | +no_opex_day | 10Y | 355 | +30.6 | +0.086 ±0.063 | +2.25 | screen ✓ |
| gold_friday_calendar_long@v3 | -no_opex_day | 5Y | 2 | +0.4 | +0.191 ±0.043 | +1.40 | n<100 |
| gold_friday_calendar_long@v3 | -no_opex_day | 10Y | 3 | +0.4 | +0.135 ±0.096 | +1.47 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 5Y | 184 | +20.1 | +0.109 ±0.093 | 1.456 | 6.2 |  |
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 10Y | 358 | +31.0 | +0.087 ±0.062 | 1.379 | 6.5 |  |
| gold_friday_calendar_long@v3 | +no_holiday_day | XAUUSD | H1 | 5Y | 181 | +17.7 | +0.098 ±0.093 | 1.4 | 6.2 |  |
| gold_friday_calendar_long@v3 | +no_holiday_day | XAUUSD | H1 | 10Y | 354 | +29.6 | +0.084 ±0.062 | 1.366 | 6.5 |  |
| gold_friday_calendar_long@v3 | -no_holiday_day | XAUUSD | H1 | 5Y | 3 | +2.4 | +0.816 ±0.828 | 151.117 | 0.0 | n<100 |
| gold_friday_calendar_long@v3 | -no_holiday_day | XAUUSD | H1 | 10Y | 4 | +1.4 | +0.359 ±0.952 | 2.402 | 1.0 | n<100 |
| gold_friday_calendar_long@v3 | +no_opex_day | XAUUSD | H1 | 5Y | 182 | +19.7 | +0.108 ±0.094 | 1.447 | 6.4 |  |
| gold_friday_calendar_long@v3 | +no_opex_day | XAUUSD | H1 | 10Y | 355 | +30.6 | +0.086 ±0.063 | 1.374 | 6.5 |  |
| gold_friday_calendar_long@v3 | -no_opex_day | XAUUSD | H1 | 5Y | 2 | +0.4 | +0.191 ±0.043 | - | 0.0 | n<100 |
| gold_friday_calendar_long@v3 | -no_opex_day | XAUUSD | H1 | 10Y | 3 | +0.4 | +0.135 ±0.096 | - | 0.0 | n<100 |
