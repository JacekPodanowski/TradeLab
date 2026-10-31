# JOB auto-stress-keltner_d1_trend-v7 | backtest | keltner_d1_trend@v7 | 2026-10-31 09:20 UTC | 16 runs in 35s
Q: Does keltner_d1_trend@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | 5Y | 319 | +153.8 | +0.482 ±0.304 | screen ✓ |
| keltner_d1_trend@v7 | base | 10Y | 602 | +135.9 | +0.226 ±0.193 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 5Y | 43 | +36.2 | +0.842 ±1.002 | 2.206 | 8.1 | n<100 |
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 10Y | 70 | +65.6 | +0.937 ±0.781 | 2.346 | 8.4 | n<100 ! |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 5Y | 44 | +20.8 | +0.473 ±0.787 | 1.669 | 7.0 | n<100 |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 10Y | 78 | +26.6 | +0.341 ±0.531 | 1.489 | 10.3 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 5Y | 38 | +8.8 | +0.231 ±0.558 | 1.401 | 5.7 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 10Y | 82 | -7.2 | -0.088 ±0.314 | 0.87 | 19.8 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 5Y | 33 | +5.0 | +0.153 ±0.598 | 1.245 | 6.5 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 10Y | 72 | -8.8 | -0.122 ±0.331 | 0.823 | 20.3 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 5Y | 35 | +5.6 | +0.160 ±0.523 | 1.276 | 7.4 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 10Y | 79 | -14.8 | -0.188 ±0.325 | 0.736 | 26.5 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 5Y | 39 | +24.4 | +0.626 ±1.355 | 1.859 | 16.3 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 10Y | 78 | +16.4 | +0.210 ±0.748 | 1.263 | 31.4 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 5Y | 44 | +28.8 | +0.656 ±0.712 | 1.989 | 7.3 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 10Y | 73 | +26.8 | +0.367 ±0.523 | 1.459 | 17.0 | n<100 ! |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 5Y | 43 | +24.1 | +0.560 ±0.913 | 1.95 | 5.3 | n<100 |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 10Y | 70 | +31.3 | +0.447 ±0.649 | 1.77 | 11.2 | n<100 |

Data warnings:
- keltner_d1_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
