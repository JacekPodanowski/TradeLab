# JOB auto-stress-keltner_breakout-v14 | backtest | keltner_breakout@v14 | 2026-10-28 07:36 UTC | 20 runs in 164s
Q: Does keltner_breakout@v14 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v14 | base | 5Y | 1009 | +180.8 | +0.179 ±0.090 | screen ✓ |
| keltner_breakout@v14 | base | 10Y | 1695 | +249.0 | +0.147 ±0.068 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v14 | base | BTCUSD | H1 | 5Y | 155 | +46.7 | +0.302 ±0.285 | 1.6 | 14.0 |  |
| keltner_breakout@v14 | base | BTCUSD | H1 | 10Y | 229 | +64.5 | +0.282 ±0.236 | 1.538 | 14.0 | ! |
| keltner_breakout@v14 | base | BTCUSD | H4 | 5Y | 56 | +30.5 | +0.545 ±0.470 | 2.05 | 5.1 | n<100 |
| keltner_breakout@v14 | base | BTCUSD | H4 | 10Y | 91 | +43.1 | +0.474 ±0.344 | 1.934 | 9.4 | n<100 ! |
| keltner_breakout@v14 | base | XAUUSD | H1 | 5Y | 181 | +30.0 | +0.166 ±0.193 | 1.348 | 16.0 |  |
| keltner_breakout@v14 | base | XAUUSD | H1 | 10Y | 280 | +60.6 | +0.216 ±0.175 | 1.433 | 17.7 |  |
| keltner_breakout@v14 | base | XAUUSD | H4 | 5Y | 76 | +12.5 | +0.165 ±0.252 | 1.455 | 7.9 | n<100 |
| keltner_breakout@v14 | base | XAUUSD | H4 | 10Y | 108 | +27.2 | +0.252 ±0.249 | 1.63 | 8.2 |  |
| keltner_breakout@v14 | base | NAS100 | H1 | 5Y | 201 | +31.7 | +0.158 ±0.211 | 1.294 | 22.1 |  |
| keltner_breakout@v14 | base | NAS100 | H1 | 10Y | 374 | +35.1 | +0.094 ±0.140 | 1.18 | 22.1 |  |
| keltner_breakout@v14 | base | NAS100 | H4 | 5Y | 71 | +8.1 | +0.114 ±0.236 | 1.276 | 9.1 | n<100 |
| keltner_breakout@v14 | base | NAS100 | H4 | 10Y | 128 | +6.0 | +0.047 ±0.165 | 1.109 | 9.1 |  |
| keltner_breakout@v14 | base | XTIUSD | H1 | 5Y | 18 | -6.6 | -0.368 ±0.304 | 0.305 | 7.6 | n<100 |
| keltner_breakout@v14 | base | XTIUSD | H1 | 10Y | 109 | -32.1 | -0.295 ±0.176 | 0.519 | 32.3 | ! |
| keltner_breakout@v14 | base | XTIUSD | H4 | 5Y | 4 | -2.8 | -0.704 ±0.308 | 0.0 | 2.8 | n<100 |
| keltner_breakout@v14 | base | XTIUSD | H4 | 10Y | 35 | -16.2 | -0.463 ±0.237 | 0.31 | 17.5 | n<100 ! |
| keltner_breakout@v14 | base | GER40 | H1 | 5Y | 179 | +27.9 | +0.156 ±0.221 | 1.3 | 14.4 |  |
| keltner_breakout@v14 | base | GER40 | H1 | 10Y | 251 | +48.5 | +0.193 ±0.188 | 1.367 | 14.4 |  |
| keltner_breakout@v14 | base | GER40 | H4 | 5Y | 68 | +2.8 | +0.040 ±0.267 | 1.079 | 7.9 | n<100 |
| keltner_breakout@v14 | base | GER40 | H4 | 10Y | 90 | +12.3 | +0.137 ±0.230 | 1.298 | 7.9 | n<100 |

Data warnings:
- keltner_breakout@v14|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
