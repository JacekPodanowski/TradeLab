# JOB auto-regime-gold_friday_calendar_long-v1 | filter | gold_friday_calendar_long@v1 | 2026-10-15 12:47 UTC | 14 runs in 72s
Q: Does gold_friday_calendar_long@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | 5Y | 254 | +15.4 | +0.061 ±0.074 | screen ✓ |
| gold_friday_calendar_long@v1 | base | 10Y | 507 | +29.5 | +0.058 ±0.051 | screen ✓ |
| gold_friday_calendar_long@v1 | +vol_calm | 5Y | 46 | -1.2 | -0.026 ±0.222 | n<100 |
| gold_friday_calendar_long@v1 | +vol_calm | 10Y | 84 | +4.2 | +0.050 ±0.162 | n<100 |
| gold_friday_calendar_long@v1 | -vol_calm | 5Y | 223 | +16.3 | +0.073 ±0.078 | screen ✓ |
| gold_friday_calendar_long@v1 | -vol_calm | 10Y | 449 | +23.7 | +0.053 ±0.052 | screen ✓ |
| gold_friday_calendar_long@v1 | +vol_expanding | 5Y | 85 | -1.5 | -0.018 ±0.118 | n<100 |
| gold_friday_calendar_long@v1 | +vol_expanding | 10Y | 192 | +2.3 | +0.012 ±0.079 |  |
| gold_friday_calendar_long@v1 | -vol_expanding | 5Y | 184 | +20.1 | +0.109 ±0.093 | screen ✓ |
| gold_friday_calendar_long@v1 | -vol_expanding | 10Y | 358 | +31.0 | +0.087 ±0.062 | screen ✓ |
| gold_friday_calendar_long@v1 | +d1_uptrend | 5Y | 195 | +9.7 | +0.050 ±0.083 | screen ✓ |
| gold_friday_calendar_long@v1 | +d1_uptrend | 10Y | 349 | +20.1 | +0.058 ±0.059 | screen ✓ |
| gold_friday_calendar_long@v1 | -d1_uptrend | 5Y | 60 | +7.0 | +0.117 ±0.168 | n<100 screen ✓ |
| gold_friday_calendar_long@v1 | -d1_uptrend | 10Y | 120 | +8.8 | +0.074 ±0.102 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 5Y | 254 | +15.4 | +0.061 ±0.074 | 1.245 | 7.7 |  |
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +29.5 | +0.058 ±0.051 | 1.25 | 7.8 |  |
| gold_friday_calendar_long@v1 | +vol_calm | XAUUSD | H1 | 5Y | 46 | -1.2 | -0.026 ±0.222 | 0.925 | 5.1 | n<100 |
| gold_friday_calendar_long@v1 | +vol_calm | XAUUSD | H1 | 10Y | 84 | +4.2 | +0.050 ±0.162 | 1.162 | 6.3 | n<100 |
| gold_friday_calendar_long@v1 | -vol_calm | XAUUSD | H1 | 5Y | 223 | +16.3 | +0.073 ±0.078 | 1.311 | 6.0 |  |
| gold_friday_calendar_long@v1 | -vol_calm | XAUUSD | H1 | 10Y | 449 | +23.7 | +0.053 ±0.052 | 1.235 | 6.0 |  |
| gold_friday_calendar_long@v1 | +vol_expanding | XAUUSD | H1 | 5Y | 85 | -1.5 | -0.018 ±0.118 | 0.933 | 3.8 | n<100 |
| gold_friday_calendar_long@v1 | +vol_expanding | XAUUSD | H1 | 10Y | 192 | +2.3 | +0.012 ±0.079 | 1.05 | 8.4 |  |
| gold_friday_calendar_long@v1 | -vol_expanding | XAUUSD | H1 | 5Y | 184 | +20.1 | +0.109 ±0.093 | 1.456 | 6.2 |  |
| gold_friday_calendar_long@v1 | -vol_expanding | XAUUSD | H1 | 10Y | 358 | +31.0 | +0.087 ±0.062 | 1.379 | 6.5 |  |
| gold_friday_calendar_long@v1 | +d1_uptrend | XAUUSD | H1 | 5Y | 195 | +9.7 | +0.050 ±0.083 | 1.195 | 5.2 |  |
| gold_friday_calendar_long@v1 | +d1_uptrend | XAUUSD | H1 | 10Y | 349 | +20.1 | +0.058 ±0.059 | 1.244 | 6.5 |  |
| gold_friday_calendar_long@v1 | -d1_uptrend | XAUUSD | H1 | 5Y | 60 | +7.0 | +0.117 ±0.168 | 1.53 | 3.9 | n<100 |
| gold_friday_calendar_long@v1 | -d1_uptrend | XAUUSD | H1 | 10Y | 120 | +8.8 | +0.074 ±0.102 | 1.363 | 3.9 |  |
