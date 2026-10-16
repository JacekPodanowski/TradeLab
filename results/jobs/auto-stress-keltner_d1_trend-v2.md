# JOB auto-stress-keltner_d1_trend-v2 | backtest | keltner_d1_trend@v2 | 2026-10-16 01:58 UTC | 16 runs in 32s
Q: Does keltner_d1_trend@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v2 | base | 5Y | 280 | +76.8 | +0.274 ±0.197 | screen ✓ |
| keltner_d1_trend@v2 | base | 10Y | 539 | +56.3 | +0.104 ±0.126 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 5Y | 38 | +12.9 | +0.339 ±0.593 | 1.633 | 6.7 | n<100 |
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 10Y | 63 | +28.9 | +0.459 ±0.487 | 1.885 | 6.7 | n<100 ! |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 5Y | 39 | +5.1 | +0.130 ±0.430 | 1.246 | 5.7 | n<100 |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 10Y | 70 | +5.1 | +0.073 ±0.302 | 1.139 | 7.4 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 5Y | 33 | +6.8 | +0.207 ±0.396 | 1.529 | 3.5 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 10Y | 75 | -4.1 | -0.055 ±0.219 | 0.882 | 13.5 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 5Y | 31 | +0.4 | +0.012 ±0.351 | 1.028 | 3.7 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 10Y | 69 | -12.0 | -0.174 ±0.200 | 0.652 | 16.1 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 5Y | 34 | +0.3 | +0.008 ±0.322 | 1.018 | 5.1 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 10Y | 73 | -10.6 | -0.145 ±0.224 | 0.706 | 15.0 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 5Y | 29 | +23.0 | +0.792 ±1.157 | 2.998 | 5.8 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 10Y | 61 | +18.5 | +0.303 ±0.609 | 1.581 | 15.4 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 5Y | 38 | +16.4 | +0.431 ±0.483 | 1.946 | 6.1 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 10Y | 63 | +15.9 | +0.252 ±0.360 | 1.459 | 10.0 | n<100 ! |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 5Y | 38 | +12.0 | +0.317 ±0.533 | 1.734 | 5.3 | n<100 |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 10Y | 65 | +14.6 | +0.225 ±0.383 | 1.532 | 8.2 | n<100 |

Data warnings:
- keltner_d1_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
