# JOB auto-regime-xauusd_h4_donchian-v5 | filter | xauusd_h4_donchian@v5 | 2026-10-15 13:31 UTC | 14 runs in 80s
Q: Does xauusd_h4_donchian@v5 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | base | 5Y | 160 | +43.3 | +0.271 ±0.172 | screen ✓ |
| xauusd_h4_donchian@v5 | base | 10Y | 301 | +45.4 | +0.151 ±0.123 | screen ✓ |
| xauusd_h4_donchian@v5 | +vol_calm | 5Y | 38 | +1.5 | +0.038 ±0.336 | n<100 |
| xauusd_h4_donchian@v5 | +vol_calm | 10Y | 73 | +6.4 | +0.088 ±0.246 | n<100 |
| xauusd_h4_donchian@v5 | -vol_calm | 5Y | 140 | +38.5 | +0.275 ±0.185 | screen ✓ |
| xauusd_h4_donchian@v5 | -vol_calm | 10Y | 248 | +36.4 | +0.147 ±0.136 | screen ✓ |
| xauusd_h4_donchian@v5 | +vol_expanding | 5Y | 53 | +41.7 | +0.786 ±0.298 | n<100 screen ✓ |
| xauusd_h4_donchian@v5 | +vol_expanding | 10Y | 91 | +39.7 | +0.437 ±0.231 | n<100 screen ✓ |
| xauusd_h4_donchian@v5 | -vol_expanding | 5Y | 115 | +9.3 | +0.081 ±0.197 |  |
| xauusd_h4_donchian@v5 | -vol_expanding | 10Y | 222 | +10.4 | +0.047 ±0.141 |  |
| xauusd_h4_donchian@v5 | +d1_uptrend | 5Y | 142 | +49.3 | +0.347 ±0.184 | screen ✓ |
| xauusd_h4_donchian@v5 | +d1_uptrend | 10Y | 248 | +53.2 | +0.214 ±0.136 | screen ✓ |
| xauusd_h4_donchian@v5 | -d1_uptrend | 5Y | 19 | -7.0 | -0.369 ±0.407 | n<100 |
| xauusd_h4_donchian@v5 | -d1_uptrend | 10Y | 40 | -14.4 | -0.360 ±0.298 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | base | XAUUSD | H4 | 5Y | 160 | +43.3 | +0.271 ±0.172 | 1.603 | 13.6 |  |
| xauusd_h4_donchian@v5 | base | XAUUSD | H4 | 10Y | 301 | +45.4 | +0.151 ±0.123 | 1.304 | 20.3 |  |
| xauusd_h4_donchian@v5 | +vol_calm | XAUUSD | H4 | 5Y | 38 | +1.5 | +0.038 ±0.336 | 1.076 | 9.1 | n<100 |
| xauusd_h4_donchian@v5 | +vol_calm | XAUUSD | H4 | 10Y | 73 | +6.4 | +0.088 ±0.246 | 1.172 | 12.5 | n<100 |
| xauusd_h4_donchian@v5 | -vol_calm | XAUUSD | H4 | 5Y | 140 | +38.5 | +0.275 ±0.185 | 1.609 | 11.5 |  |
| xauusd_h4_donchian@v5 | -vol_calm | XAUUSD | H4 | 10Y | 248 | +36.4 | +0.147 ±0.136 | 1.295 | 23.0 |  |
| xauusd_h4_donchian@v5 | +vol_expanding | XAUUSD | H4 | 5Y | 53 | +41.7 | +0.786 ±0.298 | 3.774 | 2.3 | n<100 |
| xauusd_h4_donchian@v5 | +vol_expanding | XAUUSD | H4 | 10Y | 91 | +39.7 | +0.437 ±0.231 | 2.097 | 6.6 | n<100 |
| xauusd_h4_donchian@v5 | -vol_expanding | XAUUSD | H4 | 5Y | 115 | +9.3 | +0.081 ±0.197 | 1.157 | 20.5 |  |
| xauusd_h4_donchian@v5 | -vol_expanding | XAUUSD | H4 | 10Y | 222 | +10.4 | +0.047 ±0.141 | 1.087 | 29.5 |  |
| xauusd_h4_donchian@v5 | +d1_uptrend | XAUUSD | H4 | 5Y | 142 | +49.3 | +0.347 ±0.184 | 1.817 | 7.6 |  |
| xauusd_h4_donchian@v5 | +d1_uptrend | XAUUSD | H4 | 10Y | 248 | +53.2 | +0.214 ±0.136 | 1.456 | 14.0 |  |
| xauusd_h4_donchian@v5 | -d1_uptrend | XAUUSD | H4 | 5Y | 19 | -7.0 | -0.369 ±0.407 | 0.441 | 11.3 | n<100 |
| xauusd_h4_donchian@v5 | -d1_uptrend | XAUUSD | H4 | 10Y | 40 | -14.4 | -0.360 ±0.298 | 0.493 | 20.3 | n<100 |
