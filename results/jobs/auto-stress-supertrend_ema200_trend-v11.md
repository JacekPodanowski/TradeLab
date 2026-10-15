# JOB auto-stress-supertrend_ema200_trend-v11 | backtest | supertrend_ema200_trend@v11 | 2026-10-15 13:31 UTC | 8 runs in 29s
Q: Does supertrend_ema200_trend@v11 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v11 | base | 5Y | 381 | +80.2 | +0.210 ±0.145 | screen ✓ |
| supertrend_ema200_trend@v11 | base | 10Y | 707 | +114.8 | +0.162 ±0.111 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v11 | base | BTCUSD | H1 | 5Y | 162 | +45.1 | +0.278 ±0.256 | 1.644 | 9.2 |  |
| supertrend_ema200_trend@v11 | base | BTCUSD | H1 | 10Y | 277 | +42.0 | +0.151 ±0.195 | 1.292 | 32.7 | ! |
| supertrend_ema200_trend@v11 | base | BTCUSD | H4 | 5Y | 63 | +2.7 | +0.042 ±0.341 | 1.093 | 8.9 | n<100 |
| supertrend_ema200_trend@v11 | base | BTCUSD | H4 | 10Y | 113 | +24.2 | +0.214 ±0.326 | 1.444 | 8.9 | ! |
| supertrend_ema200_trend@v11 | base | XAUUSD | H1 | 5Y | 113 | +35.8 | +0.317 ±0.248 | 1.773 | 8.6 |  |
| supertrend_ema200_trend@v11 | base | XAUUSD | H1 | 10Y | 239 | +41.4 | +0.173 ±0.147 | 1.424 | 17.1 |  |
| supertrend_ema200_trend@v11 | base | XAUUSD | H4 | 5Y | 43 | -3.4 | -0.080 ±0.207 | 0.796 | 6.6 | n<100 |
| supertrend_ema200_trend@v11 | base | XAUUSD | H4 | 10Y | 78 | +7.2 | +0.092 ±0.318 | 1.223 | 10.6 | n<100 |

Data warnings:
- supertrend_ema200_trend@v11|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
