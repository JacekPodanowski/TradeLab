# JOB auto-stress-supertrend_ema200_trend-v8 | backtest | supertrend_ema200_trend@v8 | 2026-10-14 00:49 UTC | 8 runs in 35s
Q: Does supertrend_ema200_trend@v8 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v8 | base | 5Y | 755 | +102.3 | +0.135 ±0.124 | screen ✓ |
| supertrend_ema200_trend@v8 | base | 10Y | 1312 | +181.3 | +0.138 ±0.103 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v8 | base | BTCUSD | H1 | 5Y | 282 | +38.1 | +0.135 ±0.239 | 1.216 | 22.9 |  |
| supertrend_ema200_trend@v8 | base | BTCUSD | H1 | 10Y | 429 | +67.3 | +0.157 ±0.214 | 1.231 | 27.8 | ! |
| supertrend_ema200_trend@v8 | base | BTCUSD | H4 | 5Y | 118 | +0.6 | +0.005 ±0.256 | 1.009 | 20.0 |  |
| supertrend_ema200_trend@v8 | base | BTCUSD | H4 | 10Y | 182 | +34.8 | +0.191 ±0.293 | 1.298 | 20.0 | ! |
| supertrend_ema200_trend@v8 | base | XAUUSD | H1 | 5Y | 251 | +41.2 | +0.164 ±0.190 | 1.295 | 28.6 |  |
| supertrend_ema200_trend@v8 | base | XAUUSD | H1 | 10Y | 485 | +64.9 | +0.134 ±0.149 | 1.233 | 30.3 |  |
| supertrend_ema200_trend@v8 | base | XAUUSD | H4 | 5Y | 104 | +22.3 | +0.214 ±0.302 | 1.407 | 12.7 |  |
| supertrend_ema200_trend@v8 | base | XAUUSD | H4 | 10Y | 216 | +14.3 | +0.066 ±0.198 | 1.116 | 23.2 |  |

Data warnings:
- supertrend_ema200_trend@v8|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
