# JOB auto-stress-williams_r_trend_pullback-v1 | backtest | williams_r_trend_pullback@v1 | 2026-10-16 01:59 UTC | 6 runs in 18s
Q: Does williams_r_trend_pullback@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3; EURUSD slippage 6e-05; BTCUSD slippage 30

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | base | 5Y | 528 | +9.2 | +0.017 ±0.100 |  |
| williams_r_trend_pullback@v1 | base | 10Y | 962 | -5.5 | -0.006 ±0.072 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | base | XAUUSD | H4 | 5Y | 208 | +17.2 | +0.083 ±0.148 | 1.167 | 24.9 |  |
| williams_r_trend_pullback@v1 | base | XAUUSD | H4 | 10Y | 381 | +9.0 | +0.024 ±0.110 | 1.045 | 33.0 |  |
| williams_r_trend_pullback@v1 | base | EURUSD | H4 | 5Y | 169 | -17.3 | -0.102 ±0.166 | 0.817 | 24.9 |  |
| williams_r_trend_pullback@v1 | base | EURUSD | H4 | 10Y | 322 | -20.7 | -0.064 ±0.120 | 0.883 | 29.3 |  |
| williams_r_trend_pullback@v1 | base | BTCUSD | H4 | 5Y | 151 | +9.2 | +0.061 ±0.213 | 1.114 | 12.3 |  |
| williams_r_trend_pullback@v1 | base | BTCUSD | H4 | 10Y | 259 | +6.2 | +0.024 ±0.153 | 1.044 | 26.1 | ! |

Data warnings:
- williams_r_trend_pullback@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
