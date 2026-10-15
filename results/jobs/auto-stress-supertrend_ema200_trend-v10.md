# JOB auto-stress-supertrend_ema200_trend-v10 | backtest | supertrend_ema200_trend@v10 | 2026-10-15 01:03 UTC | 8 runs in 36s
Q: Does supertrend_ema200_trend@v10 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v10 | base | 5Y | 915 | +152.1 | +0.166 ±0.091 | screen ✓ |
| supertrend_ema200_trend@v10 | base | 10Y | 1635 | +172.4 | +0.105 ±0.071 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v10 | base | BTCUSD | H1 | 5Y | 326 | +74.2 | +0.228 ±0.179 | 1.497 | 15.2 |  |
| supertrend_ema200_trend@v10 | base | BTCUSD | H1 | 10Y | 530 | +61.4 | +0.116 ±0.142 | 1.205 | 58.7 | ! |
| supertrend_ema200_trend@v10 | base | BTCUSD | H4 | 5Y | 142 | +11.2 | +0.079 ±0.221 | 1.17 | 14.5 |  |
| supertrend_ema200_trend@v10 | base | BTCUSD | H4 | 10Y | 224 | +42.8 | +0.191 ±0.229 | 1.372 | 14.5 | ! |
| supertrend_ema200_trend@v10 | base | XAUUSD | H1 | 5Y | 323 | +42.3 | +0.131 ±0.136 | 1.295 | 23.2 |  |
| supertrend_ema200_trend@v10 | base | XAUUSD | H1 | 10Y | 623 | +41.3 | +0.066 ±0.097 | 1.14 | 34.6 |  |
| supertrend_ema200_trend@v10 | base | XAUUSD | H4 | 5Y | 124 | +24.4 | +0.197 ±0.205 | 1.528 | 10.6 |  |
| supertrend_ema200_trend@v10 | base | XAUUSD | H4 | 10Y | 258 | +26.9 | +0.104 ±0.147 | 1.252 | 14.0 |  |

Data warnings:
- supertrend_ema200_trend@v10|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
