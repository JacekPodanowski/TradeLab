# JOB auto-stress-crypto_donchian_trend-v1 | backtest | crypto_donchian_trend@v1 | 2026-10-28 07:25 UTC | 4 runs in 29s
Q: Does crypto_donchian_trend@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| crypto_donchian_trend@v1 | base | 5Y | 69 | +49.8 | +0.722 ±0.587 | n<100 screen ✓ |
| crypto_donchian_trend@v1 | base | 10Y | 119 | +69.5 | +0.584 ±0.457 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v1 | base | BTCUSD | H4 | 5Y | 37 | +19.6 | +0.529 ±0.819 | 1.758 | 5.9 | n<100 |
| crypto_donchian_trend@v1 | base | BTCUSD | H4 | 10Y | 64 | +41.7 | +0.652 ±0.658 | 1.858 | 11.3 | n<100 ! |
| crypto_donchian_trend@v1 | base | ETHUSD | H4 | 5Y | 32 | +30.3 | +0.946 ±0.849 | 2.602 | 5.3 | n<100 |
| crypto_donchian_trend@v1 | base | ETHUSD | H4 | 10Y | 55 | +27.8 | +0.505 ±0.631 | 1.624 | 19.8 | n<100 ! |

Data warnings:
- crypto_donchian_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
