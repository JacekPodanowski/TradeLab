# JOB auto-stress-supertrend_ema200_trend-v3 | backtest | supertrend_ema200_trend@v3 | 2026-10-07 12:36 UTC | 8 runs in 78s
Q: Does supertrend_ema200_trend@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | 5Y | 493 | +36.7 | +0.074 ±0.116 | screen ✓ |
| supertrend_ema200_trend@v3 | base | 10Y | 882 | +31.2 | +0.035 ±0.088 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 5Y | 153 | -12.4 | -0.081 ±0.255 | 0.861 | 19.5 |  |
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 10Y | 240 | -21.3 | -0.089 ±0.213 | 0.867 | 33.8 | ! |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 5Y | 118 | +1.2 | +0.011 ±0.141 | 1.033 | 11.6 |  |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 10Y | 182 | +15.2 | +0.083 ±0.155 | 1.226 | 11.6 | ! |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 5Y | 118 | +36.0 | +0.305 ±0.292 | 1.605 | 9.6 |  |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 10Y | 244 | +29.3 | +0.120 ±0.184 | 1.22 | 23.2 |  |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 5Y | 104 | +11.8 | +0.114 ±0.163 | 1.375 | 8.9 |  |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 10Y | 216 | +8.0 | +0.037 ±0.108 | 1.116 | 13.9 |  |

Data warnings:
- supertrend_ema200_trend@v3|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
