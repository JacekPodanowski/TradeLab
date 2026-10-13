# JOB auto-stress-keltner_breakout-v3 | backtest | keltner_breakout@v3 | 2026-10-13 00:46 UTC | 20 runs in 43s
Q: Does keltner_breakout@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base | 5Y | 2831 | +96.1 | +0.034 ±0.050 | screen ✓ |
| keltner_breakout@v3 | base | 10Y | 5209 | -25.6 | -0.005 ±0.036 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base | BTCUSD | H1 | 5Y | 399 | +10.0 | +0.025 ±0.148 | 1.042 | 21.8 |  |
| keltner_breakout@v3 | base | BTCUSD | H1 | 10Y | 638 | +5.8 | +0.009 ±0.124 | 1.015 | 29.2 | ! |
| keltner_breakout@v3 | base | BTCUSD | H4 | 5Y | 117 | +39.3 | +0.336 ±0.342 | 1.621 | 8.7 |  |
| keltner_breakout@v3 | base | BTCUSD | H4 | 10Y | 221 | +61.8 | +0.280 ±0.235 | 1.502 | 10.6 | ! |
| keltner_breakout@v3 | base | XAUUSD | H1 | 5Y | 452 | +15.5 | +0.034 ±0.129 | 1.058 | 66.2 |  |
| keltner_breakout@v3 | base | XAUUSD | H1 | 10Y | 819 | +27.9 | +0.034 ±0.097 | 1.058 | 66.7 |  |
| keltner_breakout@v3 | base | XAUUSD | H4 | 5Y | 153 | +28.1 | +0.184 ±0.193 | 1.412 | 18.6 |  |
| keltner_breakout@v3 | base | XAUUSD | H4 | 10Y | 287 | +25.1 | +0.088 ±0.146 | 1.177 | 25.5 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 5Y | 446 | +25.8 | +0.058 ±0.126 | 1.105 | 39.7 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 10Y | 905 | -49.6 | -0.055 ±0.079 | 0.904 | 80.1 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 5Y | 168 | +17.6 | +0.105 ±0.153 | 1.252 | 15.4 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 10Y | 340 | -10.4 | -0.030 ±0.102 | 0.935 | 33.9 |  |
| keltner_breakout@v3 | base | XTIUSD | H1 | 5Y | 448 | -86.3 | -0.193 ±0.102 | 0.689 | 96.0 |  |
| keltner_breakout@v3 | base | XTIUSD | H1 | 10Y | 750 | -127.1 | -0.170 ±0.084 | 0.727 | 136.7 | ! |
| keltner_breakout@v3 | base | XTIUSD | H4 | 5Y | 135 | -13.6 | -0.101 ±0.209 | 0.818 | 28.2 |  |
| keltner_breakout@v3 | base | XTIUSD | H4 | 10Y | 241 | -26.6 | -0.110 ±0.143 | 0.802 | 42.5 | ! |
| keltner_breakout@v3 | base | GER40 | H1 | 5Y | 385 | +38.1 | +0.099 ±0.143 | 1.183 | 16.1 |  |
| keltner_breakout@v3 | base | GER40 | H1 | 10Y | 760 | +20.6 | +0.027 ±0.099 | 1.046 | 52.7 |  |
| keltner_breakout@v3 | base | GER40 | H4 | 5Y | 128 | +21.6 | +0.169 ±0.200 | 1.384 | 10.6 |  |
| keltner_breakout@v3 | base | GER40 | H4 | 10Y | 248 | +46.8 | +0.189 ±0.143 | 1.44 | 12.5 |  |

Data warnings:
- keltner_breakout@v3|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
