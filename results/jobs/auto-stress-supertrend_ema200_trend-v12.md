# JOB auto-stress-supertrend_ema200_trend-v12 | backtest | supertrend_ema200_trend@v12 | 2026-10-16 11:56 UTC | 8 runs in 95s
Q: Does supertrend_ema200_trend@v12 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +103.4 | +0.154 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +170.6 | +0.153 ±0.081 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +37.0 | +0.179 ±0.189 | 1.443 | 6.7 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +47.0 | +0.134 ±0.160 | 1.288 | 22.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +20.5 | +0.231 ±0.313 | 1.598 | 8.8 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +45.0 | +0.286 ±0.268 | 1.669 | 9.1 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +15.8 | +0.063 ±0.121 | 1.154 | 23.2 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +35.1 | +0.086 ±0.105 | 1.206 | 23.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.1 | +0.237 ±0.205 | 1.676 | 10.2 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +43.6 | +0.218 ±0.182 | 1.609 | 10.3 |  |

Data warnings:
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
