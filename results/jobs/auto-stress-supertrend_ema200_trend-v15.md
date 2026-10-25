# JOB auto-stress-supertrend_ema200_trend-v15 | backtest | supertrend_ema200_trend@v15 | 2026-10-25 17:30 UTC | 8 runs in 109s
Q: Does supertrend_ema200_trend@v15 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | base | 5Y | 297 | +120.3 | +0.405 ±0.162 | screen ✓ |
| supertrend_ema200_trend@v15 | base | 10Y | 440 | +181.7 | +0.413 ±0.156 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 5Y | 125 | +39.3 | +0.315 ±0.270 | 1.832 | 8.9 |  |
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 10Y | 178 | +55.0 | +0.309 ±0.257 | 1.697 | 15.9 | ! |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 5Y | 53 | +28.1 | +0.529 ±0.424 | 2.697 | 4.8 | n<100 |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 10Y | 87 | +53.0 | +0.609 ±0.414 | 2.668 | 5.3 | n<100 ! |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 5Y | 75 | +36.5 | +0.487 ±0.273 | 2.422 | 3.8 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 10Y | 110 | +44.4 | +0.403 ±0.221 | 2.181 | 5.2 |  |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 5Y | 44 | +16.4 | +0.373 ±0.381 | 2.224 | 3.9 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 10Y | 65 | +29.3 | +0.451 ±0.411 | 2.458 | 6.1 | n<100 |

Data warnings:
- supertrend_ema200_trend@v15|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
