# JOB auto-stress-keltner_breakout-v11 | backtest | keltner_breakout@v11 | 2026-10-28 07:32 UTC | 20 runs in 137s
Q: Does keltner_breakout@v11 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v11 | base | 5Y | 672 | +168.2 | +0.250 ±0.114 | screen ✓ |
| keltner_breakout@v11 | base | 10Y | 1145 | +191.9 | +0.168 ±0.085 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v11 | base | BTCUSD | H1 | 5Y | 160 | +45.3 | +0.283 ±0.279 | 1.555 | 15.1 |  |
| keltner_breakout@v11 | base | BTCUSD | H1 | 10Y | 240 | +59.5 | +0.248 ±0.227 | 1.467 | 15.1 | ! |
| keltner_breakout@v11 | base | BTCUSD | H4 | 5Y | 55 | +32.2 | +0.585 ±0.475 | 2.172 | 4.5 | n<100 |
| keltner_breakout@v11 | base | BTCUSD | H4 | 10Y | 93 | +49.5 | +0.533 ±0.355 | 2.064 | 6.1 | n<100 ! |
| keltner_breakout@v11 | base | XAUUSD | H1 | 5Y | 100 | +42.3 | +0.423 ±0.261 | 2.105 | 9.7 |  |
| keltner_breakout@v11 | base | XAUUSD | H1 | 10Y | 133 | +52.9 | +0.398 ±0.243 | 1.917 | 9.7 |  |
| keltner_breakout@v11 | base | XAUUSD | H4 | 5Y | 48 | +10.5 | +0.219 ±0.257 | 1.847 | 3.4 | n<100 |
| keltner_breakout@v11 | base | XAUUSD | H4 | 10Y | 58 | +12.7 | +0.218 ±0.280 | 1.706 | 4.4 | n<100 |
| keltner_breakout@v11 | base | NAS100 | H1 | 5Y | 148 | +36.7 | +0.248 ±0.268 | 1.461 | 11.6 |  |
| keltner_breakout@v11 | base | NAS100 | H1 | 10Y | 269 | +36.1 | +0.134 ±0.181 | 1.243 | 16.4 |  |
| keltner_breakout@v11 | base | NAS100 | H4 | 5Y | 56 | +14.1 | +0.253 ±0.274 | 1.727 | 3.2 | n<100 |
| keltner_breakout@v11 | base | NAS100 | H4 | 10Y | 97 | +14.3 | +0.147 ±0.208 | 1.355 | 5.3 | n<100 |
| keltner_breakout@v11 | base | XTIUSD | H1 | 5Y | 23 | -11.2 | -0.486 ±0.252 | 0.207 | 12.1 | n<100 |
| keltner_breakout@v11 | base | XTIUSD | H1 | 10Y | 111 | -33.3 | -0.300 ±0.173 | 0.509 | 33.5 | ! |
| keltner_breakout@v11 | base | XTIUSD | H4 | 5Y | 3 | -2.4 | -0.814 ±0.353 | 0.0 | 2.4 | n<100 |
| keltner_breakout@v11 | base | XTIUSD | H4 | 10Y | 34 | -14.7 | -0.433 ±0.243 | 0.333 | 16.0 | n<100 ! |
| keltner_breakout@v11 | base | GER40 | H1 | 5Y | 57 | +7.7 | +0.136 ±0.348 | 1.283 | 7.2 | n<100 |
| keltner_breakout@v11 | base | GER40 | H1 | 10Y | 77 | +17.9 | +0.232 ±0.320 | 1.487 | 7.2 | n<100 |
| keltner_breakout@v11 | base | GER40 | H4 | 5Y | 22 | -7.0 | -0.319 ±0.300 | 0.438 | 7.1 | n<100 |
| keltner_breakout@v11 | base | GER40 | H4 | 10Y | 33 | -2.9 | -0.088 ±0.295 | 0.813 | 8.7 | n<100 |

Data warnings:
- keltner_breakout@v11|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v11|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v11|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v11|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
