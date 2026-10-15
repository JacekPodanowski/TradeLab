# JOB auto-stress-keltner_d1_trend-v1 | backtest | keltner_d1_trend@v1 | 2026-10-15 01:38 UTC | 16 runs in 27s
Q: Does keltner_d1_trend@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | 5Y | 197 | +53.8 | +0.273 ±0.197 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +38.1 | +0.101 ±0.129 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 5Y | 24 | +16.4 | +0.685 ±0.731 | 2.707 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 10Y | 45 | +28.4 | +0.632 ±0.518 | 2.598 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.4 | +0.362 ±0.561 | 1.885 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.5 | +0.194 ±0.365 | 1.442 | 5.5 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 5Y | 24 | +1.8 | +0.074 ±0.334 | 1.23 | 2.0 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 10Y | 51 | -6.2 | -0.122 ±0.199 | 0.693 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 5Y | 20 | +1.9 | +0.095 ±0.450 | 1.229 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 10Y | 45 | -5.6 | -0.125 ±0.241 | 0.729 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 5Y | 21 | +2.0 | +0.097 ±0.362 | 1.311 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 10Y | 47 | -7.0 | -0.149 ±0.280 | 0.676 | 12.6 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 5Y | 24 | +8.5 | +0.354 ±0.730 | 1.894 | 5.0 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 10Y | 47 | +5.0 | +0.106 ±0.444 | 1.21 | 11.3 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 5Y | 28 | +8.8 | +0.314 ±0.450 | 1.822 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 10Y | 49 | +7.5 | +0.154 ±0.329 | 1.333 | 8.3 | n<100 ! |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 5Y | 30 | +5.0 | +0.166 ±0.627 | 1.347 | 5.8 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 10Y | 44 | +6.5 | +0.147 ±0.461 | 1.335 | 5.8 | n<100 |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
