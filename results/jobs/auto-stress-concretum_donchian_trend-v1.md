# JOB auto-stress-concretum_donchian_trend-v1 | backtest | concretum_donchian_trend@v1 | 2026-10-18 22:38 UTC | 4 runs in 6s
Q: Does concretum_donchian_trend@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | base | 5Y | 29 | +5.4 | +0.188 ±0.713 | n<100 |
| concretum_donchian_trend@v1 | base | 10Y | 41 | +110.6 | +2.698 ±2.960 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | base | BTCUSD | H4 | 5Y | 13 | +4.8 | +0.373 ±1.232 | 1.499 | 6.5 | n<100 |
| concretum_donchian_trend@v1 | base | BTCUSD | H4 | 10Y | 20 | +67.6 | +3.378 ±4.291 | 4.652 | 8.2 | n<100 ! |
| concretum_donchian_trend@v1 | base | ETHUSD | H4 | 5Y | 16 | +0.6 | +0.037 ±0.852 | 1.051 | 10.0 | n<100 |
| concretum_donchian_trend@v1 | base | ETHUSD | H4 | 10Y | 21 | +43.1 | +2.050 ±4.176 | 3.033 | 12.8 | n<100 ! |

Data warnings:
- concretum_donchian_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
