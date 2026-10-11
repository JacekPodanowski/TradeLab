# JOB auto-stress-supertrend_ema200_trend-v6 | backtest | supertrend_ema200_trend@v6 | 2026-10-11 17:27 UTC | 8 runs in 105s
Q: Does supertrend_ema200_trend@v6 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v6 | base | 5Y | 596 | +83.6 | +0.140 ±0.125 | screen ✓ |
| supertrend_ema200_trend@v6 | base | 10Y | 1033 | +149.6 | +0.145 ±0.104 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v6 | base | BTCUSD | H1 | 5Y | 237 | +31.7 | +0.134 ±0.243 | 1.235 | 19.5 |  |
| supertrend_ema200_trend@v6 | base | BTCUSD | H1 | 10Y | 362 | +72.9 | +0.201 ±0.217 | 1.334 | 21.4 | ! |
| supertrend_ema200_trend@v6 | base | BTCUSD | H4 | 5Y | 80 | -7.6 | -0.095 ±0.230 | 0.821 | 16.1 | n<100 |
| supertrend_ema200_trend@v6 | base | BTCUSD | H4 | 10Y | 128 | +2.7 | +0.021 ±0.264 | 1.036 | 16.1 | ! |
| supertrend_ema200_trend@v6 | base | XAUUSD | H1 | 5Y | 208 | +40.8 | +0.196 ±0.180 | 1.419 | 18.8 |  |
| supertrend_ema200_trend@v6 | base | XAUUSD | H1 | 10Y | 394 | +56.7 | +0.144 ±0.146 | 1.284 | 22.6 |  |
| supertrend_ema200_trend@v6 | base | XAUUSD | H4 | 5Y | 71 | +18.6 | +0.262 ±0.317 | 1.568 | 7.8 | n<100 |
| supertrend_ema200_trend@v6 | base | XAUUSD | H4 | 10Y | 149 | +17.2 | +0.116 ±0.212 | 1.236 | 11.2 |  |

Data warnings:
- supertrend_ema200_trend@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
