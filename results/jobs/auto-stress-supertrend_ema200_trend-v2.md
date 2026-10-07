# JOB auto-stress-supertrend_ema200_trend-v2 | backtest | supertrend_ema200_trend@v2 | 2026-10-07 11:16 UTC | 8 runs in 57s
Q: Does supertrend_ema200_trend@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v2 | base | 5Y | 755 | +43.9 | +0.058 ±0.067 | screen ✓ |
| supertrend_ema200_trend@v2 | base | 10Y | 1312 | +70.4 | +0.054 ±0.055 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v2 | base | BTCUSD | H1 | 5Y | 282 | +9.3 | +0.033 ±0.130 | 1.088 | 15.1 |  |
| supertrend_ema200_trend@v2 | base | BTCUSD | H1 | 10Y | 429 | +16.5 | +0.039 ±0.115 | 1.094 | 26.2 | ! |
| supertrend_ema200_trend@v2 | base | BTCUSD | H4 | 5Y | 118 | +1.2 | +0.011 ±0.141 | 1.033 | 11.6 |  |
| supertrend_ema200_trend@v2 | base | BTCUSD | H4 | 10Y | 182 | +15.2 | +0.083 ±0.155 | 1.226 | 11.6 | ! |
| supertrend_ema200_trend@v2 | base | XAUUSD | H1 | 5Y | 251 | +21.5 | +0.086 ±0.102 | 1.275 | 12.5 |  |
| supertrend_ema200_trend@v2 | base | XAUUSD | H1 | 10Y | 485 | +30.7 | +0.063 ±0.081 | 1.191 | 17.8 |  |
| supertrend_ema200_trend@v2 | base | XAUUSD | H4 | 5Y | 104 | +11.8 | +0.114 ±0.163 | 1.375 | 8.9 |  |
| supertrend_ema200_trend@v2 | base | XAUUSD | H4 | 10Y | 216 | +8.0 | +0.037 ±0.108 | 1.116 | 13.9 |  |

Data warnings:
- supertrend_ema200_trend@v2|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
