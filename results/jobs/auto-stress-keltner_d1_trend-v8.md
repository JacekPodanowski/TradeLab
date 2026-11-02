# JOB auto-stress-keltner_d1_trend-v8 | backtest | keltner_d1_trend@v8 | 2026-11-02 09:47 UTC | 16 runs in 34s
Q: Does keltner_d1_trend@v8 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | 5Y | 338 | +206.3 | +0.610 ±0.354 | screen ✓ |
| keltner_d1_trend@v8 | base | 10Y | 651 | +187.0 | +0.287 ±0.220 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 5Y | 45 | +51.3 | +1.140 ±1.168 | 2.632 | 9.3 | n<100 |
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 10Y | 74 | +87.2 | +1.179 ±0.902 | 2.614 | 9.3 | n<100 ! |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 5Y | 44 | +32.5 | +0.738 ±0.963 | 2.008 | 8.7 | n<100 |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 10Y | 81 | +39.9 | +0.493 ±0.627 | 1.66 | 12.0 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 5Y | 40 | +18.0 | +0.450 ±0.683 | 1.717 | 6.0 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 10Y | 90 | -5.3 | -0.059 ±0.353 | 0.92 | 27.0 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 5Y | 37 | +5.0 | +0.134 ±0.663 | 1.183 | 7.4 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 10Y | 80 | -11.7 | -0.146 ±0.364 | 0.814 | 25.8 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 5Y | 35 | +13.1 | +0.376 ±0.653 | 1.613 | 7.4 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 10Y | 82 | -7.3 | -0.088 ±0.385 | 0.884 | 27.8 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 5Y | 44 | +27.6 | +0.627 ±1.487 | 1.746 | 23.2 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 10Y | 85 | +18.2 | +0.214 ±0.843 | 1.241 | 37.7 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 5Y | 48 | +26.6 | +0.553 ±0.792 | 1.711 | 8.5 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 10Y | 82 | +29.4 | +0.358 ±0.566 | 1.405 | 19.9 | n<100 ! |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 5Y | 45 | +32.3 | +0.718 ±1.078 | 2.137 | 7.6 | n<100 |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 10Y | 77 | +36.5 | +0.473 ±0.733 | 1.702 | 17.2 | n<100 |

Data warnings:
- keltner_d1_trend@v8|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
