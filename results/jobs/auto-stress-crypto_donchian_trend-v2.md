# JOB auto-stress-crypto_donchian_trend-v2 | backtest | crypto_donchian_trend@v2 | 2026-10-26 20:16 UTC | 4 runs in 15s
Q: Does crypto_donchian_trend@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| crypto_donchian_trend@v2 | base | 5Y | 75 | +39.2 | +0.523 ±0.478 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 10Y | 126 | +63.5 | +0.504 ±0.384 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 5Y | 41 | +14.4 | +0.351 ±0.672 | 1.56 | 7.4 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 10Y | 68 | +38.0 | +0.558 ±0.585 | 1.841 | 9.7 | n<100 ! |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 5Y | 34 | +24.8 | +0.730 ±0.682 | 2.582 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 10Y | 58 | +25.5 | +0.440 ±0.480 | 1.795 | 11.4 | n<100 ! |

Data warnings:
- crypto_donchian_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
