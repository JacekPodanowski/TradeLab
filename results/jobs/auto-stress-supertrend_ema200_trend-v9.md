# JOB auto-stress-supertrend_ema200_trend-v9 | backtest | supertrend_ema200_trend@v9 | 2026-10-14 12:42 UTC | 8 runs in 34s
Q: Does supertrend_ema200_trend@v9 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +128.4 | +0.107 ±0.065 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +170.5 | +0.080 ±0.053 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 5Y | 421 | +69.6 | +0.165 ±0.125 | 1.417 | 16.9 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 10Y | 684 | +68.6 | +0.100 ±0.109 | 1.211 | 32.1 | ! |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 5Y | 189 | +14.8 | +0.079 ±0.170 | 1.2 | 12.9 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 10Y | 297 | +41.6 | +0.140 ±0.164 | 1.32 | 14.5 | ! |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 5Y | 411 | +24.5 | +0.059 ±0.097 | 1.151 | 24.2 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 10Y | 817 | +21.9 | +0.027 ±0.070 | 1.064 | 31.1 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 5Y | 181 | +19.5 | +0.108 ±0.148 | 1.29 | 9.3 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 10Y | 337 | +38.5 | +0.114 ±0.121 | 1.299 | 9.3 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
