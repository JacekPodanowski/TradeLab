# JOB supertrend-cost-stress | backtest | supertrend_ema200_trend@v1 | 2026-10-06 21:18 UTC | 8 runs in 82s
Q: Does supertrend_ema200_trend keep its result at three times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3; BTCUSD slippage 30

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v1 | base | 5Y | 1004 | +18.5 | +0.018 ±0.054 |  |
| supertrend_ema200_trend@v1 | base | 10Y | 1754 | +10.6 | +0.006 ±0.044 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v1 | base | BTCUSD | H1 | 5Y | 406 | -5.9 | -0.015 ±0.096 | 0.962 | 34.5 |  |
| supertrend_ema200_trend@v1 | base | BTCUSD | H1 | 10Y | 643 | -21.1 | -0.033 ±0.083 | 0.922 | 61.8 | ! |
| supertrend_ema200_trend@v1 | base | BTCUSD | H4 | 5Y | 118 | +1.2 | +0.011 ±0.141 | 1.033 | 11.6 |  |
| supertrend_ema200_trend@v1 | base | BTCUSD | H4 | 10Y | 182 | +15.2 | +0.083 ±0.155 | 1.226 | 11.6 | ! |
| supertrend_ema200_trend@v1 | base | XAUUSD | H1 | 5Y | 376 | +11.3 | +0.030 ±0.078 | 1.093 | 16.3 |  |
| supertrend_ema200_trend@v1 | base | XAUUSD | H1 | 10Y | 713 | +8.5 | +0.012 ±0.061 | 1.036 | 25.4 |  |
| supertrend_ema200_trend@v1 | base | XAUUSD | H4 | 5Y | 104 | +11.8 | +0.114 ±0.163 | 1.375 | 8.9 |  |
| supertrend_ema200_trend@v1 | base | XAUUSD | H4 | 10Y | 216 | +8.0 | +0.037 ±0.108 | 1.116 | 13.9 |  |

Data warnings:
- supertrend_ema200_trend@v1|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
