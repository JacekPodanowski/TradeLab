# JOB gold-friday-gates | filter | gold_friday_calendar_long@v1 | 2026-10-28 01:16 UTC | 15 runs in 74s
Q: Which year gate lifts gold_friday_calendar_long v1?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | 3Y | 151 | +12.8 | +0.085 ±0.098 | +1.42 | screen ✓ |
| gold_friday_calendar_long@v1 | base | 5Y | 254 | +15.4 | +0.061 ±0.074 | +1.34 | screen ✓ |
| gold_friday_calendar_long@v1 | base | 10Y | 507 | +29.5 | +0.058 ±0.051 | +1.88 | screen ✓ |
| gold_friday_calendar_long@v1 | +y0 | 3Y | 151 | +12.8 | +0.085 ±0.098 | +1.42 | screen ✓ |
| gold_friday_calendar_long@v1 | +y0 | 5Y | 194 | +10.9 | +0.056 ±0.084 | +1.10 | screen ✓ |
| gold_friday_calendar_long@v1 | +y0 | 10Y | 335 | +12.8 | +0.038 ±0.059 | +1.07 | screen ✓ |
| gold_friday_calendar_long@v1 | -y0 | 3Y | 0 | +0.0 | - | - | n<100 |
| gold_friday_calendar_long@v1 | -y0 | 5Y | 63 | +4.0 | +0.064 ±0.154 | +0.68 | n<100 |
| gold_friday_calendar_long@v1 | -y0 | 10Y | 125 | +13.0 | +0.104 ±0.107 | +1.59 | screen ✓ |
| gold_friday_calendar_long@v1 | +sma200 | 3Y | 145 | +8.8 | +0.061 ±0.094 | +1.07 | screen ✓ |
| gold_friday_calendar_long@v1 | +sma200 | 5Y | 195 | +9.7 | +0.050 ±0.083 | +0.99 | screen ✓ |
| gold_friday_calendar_long@v1 | +sma200 | 10Y | 349 | +20.1 | +0.058 ±0.059 | +1.60 | screen ✓ |
| gold_friday_calendar_long@v1 | -sma200 | 3Y | 6 | +4.0 | +0.665 ±0.982 | +1.09 | n<100 |
| gold_friday_calendar_long@v1 | -sma200 | 5Y | 60 | +7.0 | +0.117 ±0.168 | +1.14 | n<100 screen ✓ |
| gold_friday_calendar_long@v1 | -sma200 | 10Y | 120 | +8.8 | +0.074 ±0.102 | +1.18 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 3Y | 151 | +12.8 | +0.085 ±0.098 | 1.353 | 5.2 |  |
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 5Y | 254 | +15.4 | +0.061 ±0.074 | 1.245 | 7.7 |  |
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +29.5 | +0.058 ±0.051 | 1.25 | 7.8 |  |
| gold_friday_calendar_long@v1 | +y0 | XAUUSD | H1 | 3Y | 151 | +12.8 | +0.085 ±0.098 | 1.353 | 5.2 |  |
| gold_friday_calendar_long@v1 | +y0 | XAUUSD | H1 | 5Y | 194 | +10.9 | +0.056 ±0.084 | 1.227 | 6.5 |  |
| gold_friday_calendar_long@v1 | +y0 | XAUUSD | H1 | 10Y | 335 | +12.8 | +0.038 ±0.059 | 1.164 | 8.1 |  |
| gold_friday_calendar_long@v1 | -y0 | XAUUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| gold_friday_calendar_long@v1 | -y0 | XAUUSD | H1 | 5Y | 63 | +4.0 | +0.064 ±0.154 | 1.257 | 5.1 | n<100 |
| gold_friday_calendar_long@v1 | -y0 | XAUUSD | H1 | 10Y | 125 | +13.0 | +0.104 ±0.107 | 1.458 | 5.1 |  |
| gold_friday_calendar_long@v1 | +sma200 | XAUUSD | H1 | 3Y | 145 | +8.8 | +0.061 ±0.094 | 1.249 | 5.2 |  |
| gold_friday_calendar_long@v1 | +sma200 | XAUUSD | H1 | 5Y | 195 | +9.7 | +0.050 ±0.083 | 1.195 | 5.2 |  |
| gold_friday_calendar_long@v1 | +sma200 | XAUUSD | H1 | 10Y | 349 | +20.1 | +0.058 ±0.059 | 1.244 | 6.5 |  |
| gold_friday_calendar_long@v1 | -sma200 | XAUUSD | H1 | 3Y | 6 | +4.0 | +0.665 ±0.982 | 5.366 | 0.9 | n<100 |
| gold_friday_calendar_long@v1 | -sma200 | XAUUSD | H1 | 5Y | 60 | +7.0 | +0.117 ±0.168 | 1.53 | 3.9 | n<100 |
| gold_friday_calendar_long@v1 | -sma200 | XAUUSD | H1 | 10Y | 120 | +8.8 | +0.074 ±0.102 | 1.363 | 3.9 |  |
