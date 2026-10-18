# JOB auto-stress-supertrend_ema200_trend-v14 | backtest | supertrend_ema200_trend@v14 | 2026-10-18 00:52 UTC | 8 runs in 74s
Q: Does supertrend_ema200_trend@v14 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v14 | base | 5Y | 438 | +113.2 | +0.259 ±0.124 | screen ✓ |
| supertrend_ema200_trend@v14 | base | 10Y | 717 | +170.6 | +0.238 ±0.108 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v14 | base | BTCUSD | H1 | 5Y | 143 | +30.3 | +0.212 ±0.235 | 1.524 | 6.2 |  |
| supertrend_ema200_trend@v14 | base | BTCUSD | H1 | 10Y | 249 | +35.0 | +0.141 ±0.195 | 1.291 | 22.3 | ! |
| supertrend_ema200_trend@v14 | base | BTCUSD | H4 | 5Y | 67 | +14.9 | +0.222 ±0.383 | 1.55 | 8.8 | n<100 |
| supertrend_ema200_trend@v14 | base | BTCUSD | H4 | 10Y | 117 | +30.3 | +0.259 ±0.319 | 1.611 | 9.0 | ! |
| supertrend_ema200_trend@v14 | base | XAUUSD | H1 | 5Y | 150 | +36.7 | +0.245 ±0.173 | 1.649 | 7.1 |  |
| supertrend_ema200_trend@v14 | base | XAUUSD | H1 | 10Y | 230 | +60.1 | +0.261 ±0.151 | 1.704 | 7.1 |  |
| supertrend_ema200_trend@v14 | base | XAUUSD | H4 | 5Y | 78 | +31.4 | +0.402 ±0.289 | 2.295 | 5.3 | n<100 |
| supertrend_ema200_trend@v14 | base | XAUUSD | H4 | 10Y | 121 | +45.1 | +0.373 ±0.272 | 2.111 | 7.1 |  |

Data warnings:
- supertrend_ema200_trend@v14|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
