# JOB auto-stress-keltner_d1_trend-v6 | backtest | keltner_d1_trend@v6 | 2026-10-28 11:09 UTC | 16 runs in 43s
Q: Does keltner_d1_trend@v6 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | 5Y | 203 | +23.6 | +0.116 ±0.148 | screen ✓ |
| keltner_d1_trend@v6 | base | 10Y | 375 | +33.3 | +0.089 ±0.133 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 5Y | 28 | -0.3 | -0.011 ±0.461 | 0.98 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 10Y | 45 | +17.8 | +0.395 ±0.649 | 1.697 | 5.8 | n<100 ! |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 5Y | 27 | +3.5 | +0.128 ±0.389 | 1.274 | 5.5 | n<100 |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 10Y | 48 | +3.9 | +0.081 ±0.291 | 1.167 | 7.6 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 5Y | 27 | +0.2 | +0.006 ±0.315 | 1.013 | 4.2 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 10Y | 55 | -5.5 | -0.101 ±0.199 | 0.771 | 9.0 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 5Y | 24 | -1.6 | -0.067 ±0.351 | 0.861 | 5.1 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 10Y | 47 | -5.4 | -0.116 ±0.217 | 0.743 | 9.7 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 5Y | 25 | -0.9 | -0.036 ±0.298 | 0.911 | 4.4 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 10Y | 52 | -6.5 | -0.124 ±0.186 | 0.7 | 9.8 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 5Y | 21 | +7.3 | +0.346 ±0.659 | 1.782 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 10Y | 41 | +9.3 | +0.228 ±0.439 | 1.482 | 8.2 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 5Y | 27 | +4.0 | +0.147 ±0.455 | 1.298 | 3.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 10Y | 40 | +13.0 | +0.324 ±0.610 | 1.572 | 8.3 | n<100 ! |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 5Y | 24 | +11.5 | +0.481 ±0.420 | 3.052 | 1.5 | n<100 |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 10Y | 47 | +6.7 | +0.143 ±0.313 | 1.355 | 8.8 | n<100 |

Data warnings:
- keltner_d1_trend@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
