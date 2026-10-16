# JOB auto-regime-xauusd_h4_donchian-v6 | filter | xauusd_h4_donchian@v6 | 2026-10-16 01:06 UTC | 14 runs in 97s
Q: Does xauusd_h4_donchian@v6 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | 5Y | 131 | +52.2 | +0.398 ±0.210 | screen ✓ |
| xauusd_h4_donchian@v6 | base | 10Y | 215 | +41.8 | +0.194 ±0.162 | screen ✓ |
| xauusd_h4_donchian@v6 | +vol_calm | 5Y | 31 | +7.6 | +0.245 ±0.432 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | +vol_calm | 10Y | 58 | +12.0 | +0.206 ±0.310 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -vol_calm | 5Y | 116 | +44.5 | +0.384 ±0.223 | screen ✓ |
| xauusd_h4_donchian@v6 | -vol_calm | 10Y | 177 | +32.9 | +0.186 ±0.178 | screen ✓ |
| xauusd_h4_donchian@v6 | +vol_expanding | 5Y | 47 | +42.1 | +0.895 ±0.338 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | +vol_expanding | 10Y | 75 | +36.9 | +0.492 ±0.281 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -vol_expanding | 5Y | 90 | +24.1 | +0.268 ±0.250 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -vol_expanding | 10Y | 153 | +16.9 | +0.111 ±0.188 | screen ✓ |
| xauusd_h4_donchian@v6 | +d1_uptrend | 5Y | 125 | +49.0 | +0.392 ±0.216 | screen ✓ |
| xauusd_h4_donchian@v6 | +d1_uptrend | 10Y | 208 | +39.9 | +0.192 ±0.165 | screen ✓ |
| xauusd_h4_donchian@v6 | -d1_uptrend | 5Y | 6 | +3.1 | +0.522 ±0.992 | n<100 |
| xauusd_h4_donchian@v6 | -d1_uptrend | 10Y | 7 | +1.9 | +0.270 ±0.935 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 5Y | 131 | +52.2 | +0.398 ±0.210 | 1.764 | 10.0 |  |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 10Y | 215 | +41.8 | +0.194 ±0.162 | 1.324 | 14.4 |  |
| xauusd_h4_donchian@v6 | +vol_calm | XAUUSD | H4 | 5Y | 31 | +7.6 | +0.245 ±0.432 | 1.423 | 4.3 | n<100 |
| xauusd_h4_donchian@v6 | +vol_calm | XAUUSD | H4 | 10Y | 58 | +12.0 | +0.206 ±0.310 | 1.348 | 8.0 | n<100 |
| xauusd_h4_donchian@v6 | -vol_calm | XAUUSD | H4 | 5Y | 116 | +44.5 | +0.384 ±0.223 | 1.732 | 9.4 |  |
| xauusd_h4_donchian@v6 | -vol_calm | XAUUSD | H4 | 10Y | 177 | +32.9 | +0.186 ±0.178 | 1.309 | 15.8 |  |
| xauusd_h4_donchian@v6 | +vol_expanding | XAUUSD | H4 | 5Y | 47 | +42.1 | +0.895 ±0.338 | 3.531 | 3.2 | n<100 |
| xauusd_h4_donchian@v6 | +vol_expanding | XAUUSD | H4 | 10Y | 75 | +36.9 | +0.492 ±0.281 | 1.981 | 10.3 | n<100 |
| xauusd_h4_donchian@v6 | -vol_expanding | XAUUSD | H4 | 5Y | 90 | +24.1 | +0.268 ±0.250 | 1.477 | 10.2 | n<100 |
| xauusd_h4_donchian@v6 | -vol_expanding | XAUUSD | H4 | 10Y | 153 | +16.9 | +0.111 ±0.188 | 1.177 | 12.5 |  |
| xauusd_h4_donchian@v6 | +d1_uptrend | XAUUSD | H4 | 5Y | 125 | +49.0 | +0.392 ±0.216 | 1.745 | 12.1 |  |
| xauusd_h4_donchian@v6 | +d1_uptrend | XAUUSD | H4 | 10Y | 208 | +39.9 | +0.192 ±0.165 | 1.318 | 17.3 |  |
| xauusd_h4_donchian@v6 | -d1_uptrend | XAUUSD | H4 | 5Y | 6 | +3.1 | +0.522 ±0.992 | 2.304 | 2.4 | n<100 |
| xauusd_h4_donchian@v6 | -d1_uptrend | XAUUSD | H4 | 10Y | 7 | +1.9 | +0.270 ±0.935 | 1.518 | 3.6 | n<100 |
