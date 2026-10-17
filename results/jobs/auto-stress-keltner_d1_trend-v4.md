# JOB auto-stress-keltner_d1_trend-v4 | backtest | keltner_d1_trend@v4 | 2026-10-17 02:22 UTC | 16 runs in 150s
Q: Does keltner_d1_trend@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; GER40 slippage 1.8; US500 slippage 0.9; XAGUSD slippage 0.045; ETHUSD slippage 3; USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | 5Y | 206 | +35.0 | +0.170 ±0.186 | screen ✓ |
| keltner_d1_trend@v4 | base | 10Y | 400 | +16.1 | +0.040 ±0.119 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 5Y | 25 | +12.5 | +0.502 ±0.688 | 2.253 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 10Y | 45 | +24.7 | +0.548 ±0.485 | 2.453 | 4.5 | n<100 ! |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 5Y | 34 | +2.8 | +0.083 ±0.440 | 1.176 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 10Y | 51 | +5.0 | +0.098 ±0.333 | 1.217 | 5.6 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 5Y | 25 | +2.6 | +0.105 ±0.330 | 1.325 | 2.0 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 10Y | 51 | -6.8 | -0.133 ±0.198 | 0.673 | 10.6 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 5Y | 21 | -0.1 | -0.005 ±0.417 | 0.987 | 5.1 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 10Y | 48 | -7.5 | -0.157 ±0.217 | 0.639 | 11.8 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 5Y | 20 | +1.4 | +0.069 ±0.383 | 1.206 | 2.6 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 10Y | 49 | -7.6 | -0.156 ±0.272 | 0.666 | 14.2 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 5Y | 21 | +11.4 | +0.542 ±0.819 | 2.559 | 3.7 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 10Y | 50 | +6.8 | +0.136 ±0.420 | 1.296 | 7.1 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 5Y | 29 | -1.7 | -0.059 ±0.391 | 0.874 | 5.4 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 10Y | 54 | -2.0 | -0.037 ±0.293 | 0.928 | 7.5 | n<100 ! |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 5Y | 31 | +6.1 | +0.197 ±0.602 | 1.46 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 10Y | 52 | +3.6 | +0.069 ±0.390 | 1.155 | 7.0 | n<100 |

Data warnings:
- keltner_d1_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
