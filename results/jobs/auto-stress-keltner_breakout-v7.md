# JOB auto-stress-keltner_breakout-v7 | backtest | keltner_breakout@v7 | 2026-10-14 13:07 UTC | 20 runs in 43s
Q: Does keltner_breakout@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v7 | base | 5Y | 3666 | +13.1 | +0.004 ±0.043 |  |
| keltner_breakout@v7 | base | 10Y | 6809 | -268.5 | -0.039 ±0.031 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v7 | base | BTCUSD | H1 | 5Y | 537 | +62.8 | +0.117 ±0.127 | 1.227 | 26.1 |  |
| keltner_breakout@v7 | base | BTCUSD | H1 | 10Y | 890 | +19.5 | +0.022 ±0.105 | 1.036 | 55.8 | ! |
| keltner_breakout@v7 | base | BTCUSD | H4 | 5Y | 160 | +40.5 | +0.253 ±0.253 | 1.489 | 8.7 |  |
| keltner_breakout@v7 | base | BTCUSD | H4 | 10Y | 292 | +56.2 | +0.193 ±0.188 | 1.342 | 11.6 | ! |
| keltner_breakout@v7 | base | XAUUSD | H1 | 5Y | 554 | -20.5 | -0.037 ±0.106 | 0.935 | 58.6 |  |
| keltner_breakout@v7 | base | XAUUSD | H1 | 10Y | 1049 | -49.9 | -0.048 ±0.078 | 0.919 | 88.0 |  |
| keltner_breakout@v7 | base | XAUUSD | H4 | 5Y | 174 | -0.3 | -0.002 ±0.171 | 0.996 | 21.1 |  |
| keltner_breakout@v7 | base | XAUUSD | H4 | 10Y | 322 | -1.6 | -0.005 ±0.126 | 0.99 | 23.3 |  |
| keltner_breakout@v7 | base | NAS100 | H1 | 5Y | 626 | +39.9 | +0.064 ±0.106 | 1.117 | 31.2 |  |
| keltner_breakout@v7 | base | NAS100 | H1 | 10Y | 1236 | -82.8 | -0.067 ±0.070 | 0.885 | 135.2 |  |
| keltner_breakout@v7 | base | NAS100 | H4 | 5Y | 212 | -19.5 | -0.092 ±0.131 | 0.813 | 23.2 |  |
| keltner_breakout@v7 | base | NAS100 | H4 | 10Y | 388 | -49.0 | -0.126 ±0.099 | 0.76 | 50.9 |  |
| keltner_breakout@v7 | base | XTIUSD | H1 | 5Y | 563 | -95.8 | -0.170 ±0.095 | 0.715 | 98.0 |  |
| keltner_breakout@v7 | base | XTIUSD | H1 | 10Y | 972 | -164.0 | -0.169 ±0.075 | 0.728 | 168.1 | ! |
| keltner_breakout@v7 | base | XTIUSD | H4 | 5Y | 149 | -31.8 | -0.213 ±0.180 | 0.64 | 43.5 |  |
| keltner_breakout@v7 | base | XTIUSD | H4 | 10Y | 283 | -30.1 | -0.106 ±0.130 | 0.807 | 46.3 | ! |
| keltner_breakout@v7 | base | GER40 | H1 | 5Y | 519 | +45.2 | +0.087 ±0.131 | 1.159 | 17.8 |  |
| keltner_breakout@v7 | base | GER40 | H1 | 10Y | 1046 | +29.4 | +0.028 ±0.087 | 1.048 | 49.2 |  |
| keltner_breakout@v7 | base | GER40 | H4 | 5Y | 172 | -7.3 | -0.042 ±0.161 | 0.919 | 23.6 |  |
| keltner_breakout@v7 | base | GER40 | H4 | 10Y | 331 | +3.8 | +0.012 ±0.134 | 1.022 | 28.8 |  |

Data warnings:
- keltner_breakout@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
