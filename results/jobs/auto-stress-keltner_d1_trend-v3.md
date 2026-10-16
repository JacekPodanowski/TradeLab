# JOB auto-stress-keltner_d1_trend-v3 | backtest | keltner_d1_trend@v3 | 2026-10-16 13:16 UTC | 16 runs in 157s
Q: Does keltner_d1_trend@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | base | 5Y | 152 | +45.2 | +0.297 ±0.243 | screen ✓ |
| keltner_d1_trend@v3 | base | 10Y | 288 | +36.6 | +0.127 ±0.154 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 5Y | 16 | +12.4 | +0.777 ±1.004 | 3.105 | 2.0 | n<100 |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 10Y | 33 | +19.1 | +0.579 ±0.601 | 2.504 | 4.3 | n<100 ! |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 5Y | 26 | +6.9 | +0.265 ±0.563 | 1.584 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 10Y | 38 | +10.3 | +0.272 ±0.436 | 1.61 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 5Y | 20 | +2.4 | +0.119 ±0.391 | 1.367 | 2.0 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 10Y | 43 | -4.8 | -0.113 ±0.222 | 0.716 | 8.4 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 5Y | 16 | +1.0 | +0.063 ±0.532 | 1.143 | 3.3 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 10Y | 34 | -4.7 | -0.137 ±0.292 | 0.711 | 9.0 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 5Y | 14 | +3.2 | +0.232 ±0.517 | 1.759 | 2.2 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 10Y | 41 | -5.0 | -0.122 ±0.320 | 0.741 | 11.6 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 5Y | 16 | +11.3 | +0.706 ±1.061 | 2.958 | 2.6 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 10Y | 31 | +10.7 | +0.345 ±0.638 | 1.755 | 6.1 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 5Y | 17 | +1.2 | +0.073 ±0.616 | 1.152 | 2.9 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 10Y | 34 | +4.9 | +0.143 ±0.417 | 1.301 | 3.4 | n<100 ! |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 5Y | 27 | +6.7 | +0.246 ±0.688 | 1.557 | 4.1 | n<100 |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 10Y | 34 | +6.1 | +0.179 ±0.556 | 1.42 | 4.1 | n<100 |

Data warnings:
- keltner_d1_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
