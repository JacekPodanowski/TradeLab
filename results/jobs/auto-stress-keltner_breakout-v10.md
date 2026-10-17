# JOB auto-stress-keltner_breakout-v10 | backtest | keltner_breakout@v10 | 2026-10-17 01:11 UTC | 20 runs in 144s
Q: Does keltner_breakout@v10 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v10 | base | 5Y | 1728 | +95.0 | +0.055 ±0.065 | screen ✓ |
| keltner_breakout@v10 | base | 10Y | 3139 | +68.8 | +0.022 ±0.047 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v10 | base | BTCUSD | H1 | 5Y | 234 | +27.0 | +0.115 ±0.203 | 1.223 | 20.4 |  |
| keltner_breakout@v10 | base | BTCUSD | H1 | 10Y | 403 | +15.8 | +0.039 ±0.156 | 1.066 | 46.3 | ! |
| keltner_breakout@v10 | base | BTCUSD | H4 | 5Y | 72 | +32.6 | +0.452 ±0.413 | 1.876 | 5.4 | n<100 |
| keltner_breakout@v10 | base | BTCUSD | H4 | 10Y | 145 | +48.7 | +0.336 ±0.284 | 1.595 | 8.0 | ! |
| keltner_breakout@v10 | base | XAUUSD | H1 | 5Y | 302 | -11.9 | -0.039 ±0.137 | 0.928 | 58.0 |  |
| keltner_breakout@v10 | base | XAUUSD | H1 | 10Y | 501 | -10.5 | -0.021 ±0.114 | 0.963 | 59.3 |  |
| keltner_breakout@v10 | base | XAUUSD | H4 | 5Y | 110 | -4.5 | -0.041 ±0.197 | 0.914 | 24.6 |  |
| keltner_breakout@v10 | base | XAUUSD | H4 | 10Y | 171 | +6.8 | +0.040 ±0.178 | 1.082 | 25.7 |  |
| keltner_breakout@v10 | base | NAS100 | H1 | 5Y | 315 | +25.6 | +0.081 ±0.155 | 1.147 | 23.4 |  |
| keltner_breakout@v10 | base | NAS100 | H1 | 10Y | 555 | -1.7 | -0.003 ±0.107 | 0.995 | 43.4 |  |
| keltner_breakout@v10 | base | NAS100 | H4 | 5Y | 104 | +5.3 | +0.051 ±0.180 | 1.122 | 9.9 |  |
| keltner_breakout@v10 | base | NAS100 | H4 | 10Y | 180 | +2.6 | +0.015 ±0.137 | 1.033 | 9.9 |  |
| keltner_breakout@v10 | base | XTIUSD | H1 | 5Y | 241 | -23.4 | -0.097 ±0.157 | 0.831 | 33.9 |  |
| keltner_breakout@v10 | base | XTIUSD | H1 | 10Y | 450 | -64.1 | -0.142 ±0.113 | 0.764 | 73.8 | ! |
| keltner_breakout@v10 | base | XTIUSD | H4 | 5Y | 68 | -5.3 | -0.078 ±0.332 | 0.864 | 14.8 | n<100 |
| keltner_breakout@v10 | base | XTIUSD | H4 | 10Y | 139 | -5.2 | -0.037 ±0.210 | 0.932 | 22.5 | ! |
| keltner_breakout@v10 | base | GER40 | H1 | 5Y | 207 | +42.7 | +0.206 ±0.222 | 1.401 | 16.2 |  |
| keltner_breakout@v10 | base | GER40 | H1 | 10Y | 441 | +53.3 | +0.121 ±0.135 | 1.223 | 19.3 |  |
| keltner_breakout@v10 | base | GER40 | H4 | 5Y | 75 | +6.9 | +0.093 ±0.266 | 1.185 | 7.9 | n<100 |
| keltner_breakout@v10 | base | GER40 | H4 | 10Y | 154 | +23.0 | +0.149 ±0.190 | 1.324 | 8.4 |  |

Data warnings:
- keltner_breakout@v10|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
