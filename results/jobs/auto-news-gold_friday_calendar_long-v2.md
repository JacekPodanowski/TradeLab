# JOB auto-news-gold_friday_calendar_long-v2 | filter | gold_friday_calendar_long@v2 | 2026-10-27 23:30 UTC | 10 runs in 73s
Q: Does gold_friday_calendar_long@v2 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | 5Y | 138 | +11.9 | +0.086 ±0.105 | +1.35 | screen ✓ |
| gold_friday_calendar_long@v2 | base | 10Y | 234 | +13.6 | +0.058 ±0.074 | +1.29 | screen ✓ |
| gold_friday_calendar_long@v2 | +no_holiday_day | 5Y | 135 | +9.5 | +0.070 ±0.105 | +1.10 | screen ✓ |
| gold_friday_calendar_long@v2 | +no_holiday_day | 10Y | 230 | +12.1 | +0.053 ±0.074 | +1.17 | screen ✓ |
| gold_friday_calendar_long@v2 | -no_holiday_day | 5Y | 3 | +2.4 | +0.816 ±0.828 | +1.31 | n<100 |
| gold_friday_calendar_long@v2 | -no_holiday_day | 10Y | 4 | +1.4 | +0.359 ±0.952 | +0.68 | n<100 |
| gold_friday_calendar_long@v2 | +no_opex_day | 5Y | 136 | +11.5 | +0.085 ±0.107 | +1.31 | screen ✓ |
| gold_friday_calendar_long@v2 | +no_opex_day | 10Y | 232 | +13.2 | +0.057 ±0.075 | +1.25 | screen ✓ |
| gold_friday_calendar_long@v2 | -no_opex_day | 5Y | 2 | +0.4 | +0.191 ±0.043 | +1.40 | n<100 |
| gold_friday_calendar_long@v2 | -no_opex_day | 10Y | 2 | +0.4 | +0.191 ±0.043 | +1.40 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 5Y | 138 | +11.9 | +0.086 ±0.105 | 1.348 | 5.2 |  |
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 10Y | 234 | +13.6 | +0.058 ±0.074 | 1.249 | 5.2 |  |
| gold_friday_calendar_long@v2 | +no_holiday_day | XAUUSD | H1 | 5Y | 135 | +9.5 | +0.070 ±0.105 | 1.277 | 5.9 |  |
| gold_friday_calendar_long@v2 | +no_holiday_day | XAUUSD | H1 | 10Y | 230 | +12.1 | +0.053 ±0.074 | 1.226 | 5.9 |  |
| gold_friday_calendar_long@v2 | -no_holiday_day | XAUUSD | H1 | 5Y | 3 | +2.4 | +0.816 ±0.828 | 151.117 | 0.0 | n<100 |
| gold_friday_calendar_long@v2 | -no_holiday_day | XAUUSD | H1 | 10Y | 4 | +1.4 | +0.359 ±0.952 | 2.402 | 1.0 | n<100 |
| gold_friday_calendar_long@v2 | +no_opex_day | XAUUSD | H1 | 5Y | 136 | +11.5 | +0.085 ±0.107 | 1.337 | 5.3 |  |
| gold_friday_calendar_long@v2 | +no_opex_day | XAUUSD | H1 | 10Y | 232 | +13.2 | +0.057 ±0.075 | 1.242 | 5.3 |  |
| gold_friday_calendar_long@v2 | -no_opex_day | XAUUSD | H1 | 5Y | 2 | +0.4 | +0.191 ±0.043 | - | 0.0 | n<100 |
| gold_friday_calendar_long@v2 | -no_opex_day | XAUUSD | H1 | 10Y | 2 | +0.4 | +0.191 ±0.043 | - | 0.0 | n<100 |
