# JOB three-red-more-indices | backtest | three_red_vol_reversion@v1 | 2026-10-22 07:23 UTC | 9 runs in 11s
Q: Does three_red_vol_reversion@v1 (buy after three red days in high volatility) earn on GER40, UK100, JP225 H4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| three_red_vol_reversion@v1 | base | 3Y | 53 | -0.5 | -0.009 ±0.212 | n<100 |
| three_red_vol_reversion@v1 | base | 5Y | 91 | -4.5 | -0.050 ±0.164 | n<100 |
| three_red_vol_reversion@v1 | base | 10Y | 166 | -11.4 | -0.069 ±0.119 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| three_red_vol_reversion@v1 | base | GER40 | H4 | 3Y | 19 | +3.0 | +0.157 ±0.357 | 1.414 | 3.2 | n<100 |
| three_red_vol_reversion@v1 | base | GER40 | H4 | 5Y | 34 | +5.2 | +0.154 ±0.271 | 1.389 | 3.2 | n<100 |
| three_red_vol_reversion@v1 | base | GER40 | H4 | 10Y | 55 | +3.6 | +0.066 ±0.214 | 1.152 | 6.0 | n<100 |
| three_red_vol_reversion@v1 | base | UK100 | H4 | 3Y | 18 | -2.0 | -0.113 ±0.354 | 0.761 | 3.9 | n<100 |
| three_red_vol_reversion@v1 | base | UK100 | H4 | 5Y | 27 | -5.5 | -0.205 ±0.295 | 0.627 | 7.4 | n<100 |
| three_red_vol_reversion@v1 | base | UK100 | H4 | 10Y | 52 | -11.2 | -0.215 ±0.203 | 0.6 | 15.7 | n<100 |
| three_red_vol_reversion@v1 | base | JP225 | H4 | 3Y | 16 | -1.4 | -0.090 ±0.408 | 0.828 | 3.5 | n<100 |
| three_red_vol_reversion@v1 | base | JP225 | H4 | 5Y | 30 | -4.2 | -0.141 ±0.283 | 0.732 | 7.4 | n<100 |
| three_red_vol_reversion@v1 | base | JP225 | H4 | 10Y | 59 | -3.8 | -0.065 ±0.200 | 0.865 | 9.6 | n<100 |
