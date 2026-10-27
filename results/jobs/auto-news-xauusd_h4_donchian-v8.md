# JOB auto-news-xauusd_h4_donchian-v8 | filter | xauusd_h4_donchian@v8 | 2026-10-27 15:35 UTC | 10 runs in 114s
Q: Does xauusd_h4_donchian@v8 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | base | 5Y | 117 | +59.1 | +0.506 ±0.182 | +4.26 | screen ✓ |
| xauusd_h4_donchian@v8 | base | 10Y | 189 | +64.7 | +0.342 ±0.146 | +3.74 | screen ✓ |
| xauusd_h4_donchian@v8 | +no_holiday_day | 5Y | 118 | +55.7 | +0.472 ±0.183 | +4.00 | screen ✓ |
| xauusd_h4_donchian@v8 | +no_holiday_day | 10Y | 189 | +62.2 | +0.329 ±0.146 | +3.60 | screen ✓ |
| xauusd_h4_donchian@v8 | -no_holiday_day | 5Y | 3 | +4.2 | +1.398 ±0.063 | +1.73 | n<100 |
| xauusd_h4_donchian@v8 | -no_holiday_day | 10Y | 8 | +6.1 | +0.759 ±0.652 | +1.66 | n<100 |
| xauusd_h4_donchian@v8 | +no_opex_day | 5Y | 115 | +51.8 | +0.450 ±0.187 | +3.74 | screen ✓ |
| xauusd_h4_donchian@v8 | +no_opex_day | 10Y | 185 | +56.9 | +0.308 ±0.148 | +3.33 | screen ✓ |
| xauusd_h4_donchian@v8 | -no_opex_day | 5Y | 8 | +5.7 | +0.718 ±0.651 | +1.60 | n<100 |
| xauusd_h4_donchian@v8 | -no_opex_day | 10Y | 13 | +5.4 | +0.412 ±0.564 | +1.18 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 5Y | 117 | +59.1 | +0.506 ±0.182 | 2.303 | 4.4 |  |
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 10Y | 189 | +64.7 | +0.342 ±0.146 | 1.756 | 9.3 |  |
| xauusd_h4_donchian@v8 | +no_holiday_day | XAUUSD | H4 | 5Y | 118 | +55.7 | +0.472 ±0.183 | 2.173 | 4.4 |  |
| xauusd_h4_donchian@v8 | +no_holiday_day | XAUUSD | H4 | 10Y | 189 | +62.2 | +0.329 ±0.146 | 1.719 | 9.3 |  |
| xauusd_h4_donchian@v8 | -no_holiday_day | XAUUSD | H4 | 5Y | 3 | +4.2 | +1.398 ±0.063 | - | 0.0 | n<100 |
| xauusd_h4_donchian@v8 | -no_holiday_day | XAUUSD | H4 | 10Y | 8 | +6.1 | +0.759 ±0.652 | 3.881 | 1.1 | n<100 |
| xauusd_h4_donchian@v8 | +no_opex_day | XAUUSD | H4 | 5Y | 115 | +51.8 | +0.450 ±0.187 | 2.087 | 5.7 |  |
| xauusd_h4_donchian@v8 | +no_opex_day | XAUUSD | H4 | 10Y | 185 | +56.9 | +0.308 ±0.148 | 1.655 | 10.7 |  |
| xauusd_h4_donchian@v8 | -no_opex_day | XAUUSD | H4 | 5Y | 8 | +5.7 | +0.718 ±0.651 | 3.744 | 2.1 | n<100 |
| xauusd_h4_donchian@v8 | -no_opex_day | XAUUSD | H4 | 10Y | 13 | +5.4 | +0.412 ±0.564 | 2.003 | 2.1 | n<100 |
