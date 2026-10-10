# JOB auto-stress-supertrend_ema200_trend-v5 | backtest | supertrend_ema200_trend@v5 | 2026-10-10 11:13 UTC | 8 runs in 91s
Q: Does supertrend_ema200_trend@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v5 | base | 5Y | 479 | +36.7 | +0.077 ±0.121 | screen ✓ |
| supertrend_ema200_trend@v5 | base | 10Y | 845 | +118.0 | +0.140 ±0.114 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v5 | base | BTCUSD | H1 | 5Y | 182 | -8.0 | -0.044 ±0.207 | 0.924 | 22.9 |  |
| supertrend_ema200_trend@v5 | base | BTCUSD | H1 | 10Y | 279 | +41.6 | +0.149 ±0.230 | 1.248 | 22.9 | ! |
| supertrend_ema200_trend@v5 | base | BTCUSD | H4 | 5Y | 78 | +3.8 | +0.049 ±0.284 | 1.099 | 11.3 | n<100 |
| supertrend_ema200_trend@v5 | base | BTCUSD | H4 | 10Y | 128 | +31.2 | +0.244 ±0.332 | 1.428 | 11.3 | ! |
| supertrend_ema200_trend@v5 | base | XAUUSD | H1 | 5Y | 151 | +29.9 | +0.198 ±0.200 | 1.43 | 13.4 |  |
| supertrend_ema200_trend@v5 | base | XAUUSD | H1 | 10Y | 290 | +32.7 | +0.113 ±0.166 | 1.221 | 21.4 |  |
| supertrend_ema200_trend@v5 | base | XAUUSD | H4 | 5Y | 68 | +11.1 | +0.163 ±0.336 | 1.31 | 6.5 | n<100 |
| supertrend_ema200_trend@v5 | base | XAUUSD | H4 | 10Y | 148 | +12.6 | +0.085 ±0.213 | 1.169 | 7.8 |  |

Data warnings:
- supertrend_ema200_trend@v5|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
