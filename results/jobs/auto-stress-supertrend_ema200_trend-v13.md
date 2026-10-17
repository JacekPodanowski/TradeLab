# JOB auto-stress-supertrend_ema200_trend-v13 | backtest | supertrend_ema200_trend@v13 | 2026-10-17 13:11 UTC | 8 runs in 147s
Q: Does supertrend_ema200_trend@v13 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | 5Y | 512 | +131.3 | +0.256 ±0.114 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 10Y | 815 | +195.1 | +0.239 ±0.102 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 5Y | 193 | +42.2 | +0.219 ±0.200 | 1.548 | 5.9 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 10Y | 327 | +54.8 | +0.168 ±0.170 | 1.362 | 19.7 | ! |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 5Y | 89 | +20.5 | +0.231 ±0.313 | 1.598 | 8.8 | n<100 |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 10Y | 153 | +41.7 | +0.273 ±0.272 | 1.644 | 8.8 | ! |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 5Y | 152 | +36.9 | +0.243 ±0.171 | 1.648 | 5.7 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 10Y | 220 | +51.1 | +0.232 ±0.144 | 1.63 | 6.4 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 5Y | 78 | +31.6 | +0.405 ±0.289 | 2.317 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 10Y | 115 | +47.5 | +0.413 ±0.283 | 2.294 | 5.8 |  |

Data warnings:
- supertrend_ema200_trend@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
