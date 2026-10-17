# JOB auto-stress-keltner_breakout-v12 | backtest | keltner_breakout@v12 | 2026-10-17 13:09 UTC | 20 runs in 307s
Q: Does keltner_breakout@v12 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | 5Y | 877 | +158.0 | +0.180 ±0.097 | screen ✓ |
| keltner_breakout@v12 | base | 10Y | 1620 | +177.4 | +0.110 ±0.068 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | BTCUSD | H1 | 5Y | 100 | +31.1 | +0.311 ±0.403 | 1.557 | 10.0 |  |
| keltner_breakout@v12 | base | BTCUSD | H1 | 10Y | 174 | +49.8 | +0.286 ±0.285 | 1.511 | 11.5 | ! |
| keltner_breakout@v12 | base | BTCUSD | H4 | 5Y | 36 | +40.2 | +1.118 ±0.701 | 3.571 | 3.6 | n<100 |
| keltner_breakout@v12 | base | BTCUSD | H4 | 10Y | 80 | +56.3 | +0.703 ±0.419 | 2.43 | 5.1 | n<100 ! |
| keltner_breakout@v12 | base | XAUUSD | H1 | 5Y | 177 | +13.2 | +0.075 ±0.178 | 1.145 | 28.8 |  |
| keltner_breakout@v12 | base | XAUUSD | H1 | 10Y | 261 | +22.2 | +0.085 ±0.158 | 1.158 | 28.8 |  |
| keltner_breakout@v12 | base | XAUUSD | H4 | 5Y | 85 | +3.9 | +0.046 ±0.216 | 1.111 | 11.0 | n<100 |
| keltner_breakout@v12 | base | XAUUSD | H4 | 10Y | 118 | +15.6 | +0.132 ±0.217 | 1.302 | 11.1 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 5Y | 178 | +19.3 | +0.109 ±0.213 | 1.198 | 14.8 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 10Y | 358 | +20.1 | +0.056 ±0.137 | 1.105 | 21.2 |  |
| keltner_breakout@v12 | base | NAS100 | H4 | 5Y | 71 | +10.4 | +0.146 ±0.239 | 1.362 | 7.9 | n<100 |
| keltner_breakout@v12 | base | NAS100 | H4 | 10Y | 135 | +12.3 | +0.091 ±0.166 | 1.217 | 7.9 |  |
| keltner_breakout@v12 | base | XTIUSD | H1 | 5Y | 50 | +4.1 | +0.083 ±0.322 | 1.184 | 8.2 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H1 | 10Y | 131 | -22.8 | -0.174 ±0.179 | 0.696 | 30.7 | ! |
| keltner_breakout@v12 | base | XTIUSD | H4 | 5Y | 18 | +8.6 | +0.479 ±1.018 | 1.943 | 5.4 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H4 | 10Y | 51 | -4.4 | -0.087 ±0.403 | 0.855 | 18.5 | n<100 ! |
| keltner_breakout@v12 | base | GER40 | H1 | 5Y | 114 | +19.2 | +0.168 ±0.283 | 1.324 | 13.1 |  |
| keltner_breakout@v12 | base | GER40 | H1 | 10Y | 227 | +17.0 | +0.075 ±0.184 | 1.134 | 20.6 |  |
| keltner_breakout@v12 | base | GER40 | H4 | 5Y | 48 | +7.9 | +0.165 ±0.363 | 1.322 | 6.1 | n<100 |
| keltner_breakout@v12 | base | GER40 | H4 | 10Y | 85 | +11.4 | +0.134 ±0.255 | 1.274 | 10.8 | n<100 |

Data warnings:
- keltner_breakout@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
