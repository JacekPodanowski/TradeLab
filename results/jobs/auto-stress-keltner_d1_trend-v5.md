# JOB auto-stress-keltner_d1_trend-v5 | backtest | keltner_d1_trend@v5 | 2026-10-28 02:38 UTC | 16 runs in 79s
Q: Does keltner_d1_trend@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | 5Y | 170 | +57.1 | +0.336 ±0.286 | screen ✓ |
| keltner_d1_trend@v5 | base | 10Y | 299 | +52.6 | +0.176 ±0.185 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 5Y | 25 | +13.6 | +0.544 ±0.792 | 2.112 | 2.7 | n<100 |
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 10Y | 39 | +20.5 | +0.524 ±0.610 | 2.102 | 4.7 | n<100 ! |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 5Y | 29 | +3.6 | +0.123 ±0.527 | 1.237 | 5.7 | n<100 |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 10Y | 42 | +5.4 | +0.129 ±0.419 | 1.248 | 8.9 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 5Y | 25 | +2.4 | +0.095 ±0.362 | 1.246 | 4.4 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 10Y | 55 | -4.1 | -0.075 ±0.215 | 0.826 | 7.7 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 5Y | 26 | -4.2 | -0.163 ±0.353 | 0.659 | 6.6 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 10Y | 39 | -8.0 | -0.204 ±0.275 | 0.602 | 10.3 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 5Y | 17 | +4.2 | +0.250 ±0.572 | 1.647 | 3.3 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 10Y | 48 | -2.5 | -0.053 ±0.318 | 0.891 | 10.2 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 5Y | 14 | +23.1 | +1.648 ±2.322 | 6.264 | 2.6 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 10Y | 23 | +17.9 | +0.779 ±1.449 | 2.707 | 8.0 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 5Y | 14 | -0.0 | -0.001 ±0.721 | 0.998 | 4.4 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 10Y | 30 | +8.5 | +0.284 ±0.534 | 1.527 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 5Y | 20 | +14.5 | +0.724 ±0.921 | 3.222 | 3.0 | n<100 |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 10Y | 23 | +14.9 | +0.649 ±0.802 | 3.267 | 3.0 | n<100 |

Data warnings:
- keltner_d1_trend@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
