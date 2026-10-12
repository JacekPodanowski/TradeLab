# JOB auto-stress-supertrend_ema200_trend-v7 | backtest | supertrend_ema200_trend@v7 | 2026-10-12 13:00 UTC | 8 runs in 40s
Q: Does supertrend_ema200_trend@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | 5Y | 755 | +91.8 | +0.122 ±0.108 | screen ✓ |
| supertrend_ema200_trend@v7 | base | 10Y | 1312 | +178.6 | +0.136 ±0.090 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | BTCUSD | H1 | 5Y | 282 | +38.3 | +0.136 ±0.211 | 1.245 | 20.8 |  |
| supertrend_ema200_trend@v7 | base | BTCUSD | H1 | 10Y | 429 | +70.1 | +0.163 ±0.189 | 1.273 | 23.2 | ! |
| supertrend_ema200_trend@v7 | base | BTCUSD | H4 | 5Y | 118 | -2.0 | -0.017 ±0.222 | 0.967 | 17.9 |  |
| supertrend_ema200_trend@v7 | base | BTCUSD | H4 | 10Y | 182 | +28.5 | +0.157 ±0.253 | 1.274 | 17.9 | ! |
| supertrend_ema200_trend@v7 | base | XAUUSD | H1 | 5Y | 251 | +37.7 | +0.150 ±0.163 | 1.311 | 23.8 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H1 | 10Y | 485 | +63.0 | +0.130 ±0.131 | 1.257 | 24.6 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H4 | 5Y | 104 | +17.8 | +0.171 ±0.261 | 1.355 | 10.9 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H4 | 10Y | 216 | +17.0 | +0.078 ±0.173 | 1.157 | 17.3 |  |

Data warnings:
- supertrend_ema200_trend@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
