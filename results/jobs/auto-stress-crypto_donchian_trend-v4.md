# JOB auto-stress-crypto_donchian_trend-v4 | backtest | crypto_donchian_trend@v4 | 2026-10-26 20:17 UTC | 4 runs in 19s
Q: Does crypto_donchian_trend@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | base | 5Y | 100 | +34.5 | +0.345 ±0.380 | screen ✓ |
| crypto_donchian_trend@v4 | base | 10Y | 163 | +50.0 | +0.307 ±0.312 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 5Y | 52 | +11.5 | +0.222 ±0.549 | 1.346 | 7.5 | n<100 |
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 10Y | 84 | +33.2 | +0.395 ±0.490 | 1.575 | 13.0 | n<100 ! |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 5Y | 48 | +23.0 | +0.480 ±0.526 | 1.961 | 7.2 | n<100 |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 10Y | 79 | +16.8 | +0.212 ±0.381 | 1.354 | 18.3 | n<100 ! |

Data warnings:
- crypto_donchian_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
