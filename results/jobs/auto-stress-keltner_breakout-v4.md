# JOB auto-stress-keltner_breakout-v4 | backtest | keltner_breakout@v4 | 2026-10-13 13:09 UTC | 20 runs in 40s
Q: Does keltner_breakout@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | 5Y | 2837 | +99.7 | +0.035 ±0.049 | screen ✓ |
| keltner_breakout@v4 | base | 10Y | 5221 | -15.1 | -0.003 ±0.036 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | BTCUSD | H1 | 5Y | 400 | +8.8 | +0.022 ±0.146 | 1.038 | 20.3 |  |
| keltner_breakout@v4 | base | BTCUSD | H1 | 10Y | 639 | +4.6 | +0.007 ±0.124 | 1.012 | 31.8 | ! |
| keltner_breakout@v4 | base | BTCUSD | H4 | 5Y | 117 | +41.9 | +0.358 ±0.341 | 1.69 | 8.7 |  |
| keltner_breakout@v4 | base | BTCUSD | H4 | 10Y | 222 | +62.5 | +0.281 ±0.233 | 1.518 | 11.2 | ! |
| keltner_breakout@v4 | base | XAUUSD | H1 | 5Y | 454 | +17.3 | +0.038 ±0.126 | 1.067 | 61.7 |  |
| keltner_breakout@v4 | base | XAUUSD | H1 | 10Y | 822 | +34.3 | +0.042 ±0.096 | 1.073 | 62.0 |  |
| keltner_breakout@v4 | base | XAUUSD | H4 | 5Y | 155 | +25.0 | +0.161 ±0.189 | 1.37 | 18.7 |  |
| keltner_breakout@v4 | base | XAUUSD | H4 | 10Y | 289 | +23.3 | +0.081 ±0.143 | 1.17 | 25.3 |  |
| keltner_breakout@v4 | base | NAS100 | H1 | 5Y | 447 | +25.3 | +0.057 ±0.124 | 1.105 | 40.9 |  |
| keltner_breakout@v4 | base | NAS100 | H1 | 10Y | 909 | -53.0 | -0.058 ±0.078 | 0.895 | 83.9 |  |
| keltner_breakout@v4 | base | NAS100 | H4 | 5Y | 168 | +19.9 | +0.119 ±0.152 | 1.295 | 14.4 |  |
| keltner_breakout@v4 | base | NAS100 | H4 | 10Y | 340 | -7.8 | -0.023 ±0.101 | 0.95 | 34.7 |  |
| keltner_breakout@v4 | base | XTIUSD | H1 | 5Y | 448 | -87.7 | -0.196 ±0.102 | 0.682 | 97.5 |  |
| keltner_breakout@v4 | base | XTIUSD | H1 | 10Y | 751 | -127.3 | -0.170 ±0.083 | 0.724 | 135.8 | ! |
| keltner_breakout@v4 | base | XTIUSD | H4 | 5Y | 135 | -13.3 | -0.098 ±0.209 | 0.822 | 27.9 |  |
| keltner_breakout@v4 | base | XTIUSD | H4 | 10Y | 241 | -26.2 | -0.109 ±0.143 | 0.805 | 42.1 | ! |
| keltner_breakout@v4 | base | GER40 | H1 | 5Y | 385 | +40.7 | +0.106 ±0.143 | 1.199 | 16.6 |  |
| keltner_breakout@v4 | base | GER40 | H1 | 10Y | 760 | +26.2 | +0.035 ±0.098 | 1.06 | 51.4 |  |
| keltner_breakout@v4 | base | GER40 | H4 | 5Y | 128 | +21.6 | +0.169 ±0.200 | 1.384 | 10.6 |  |
| keltner_breakout@v4 | base | GER40 | H4 | 10Y | 248 | +48.3 | +0.195 ±0.142 | 1.461 | 12.5 |  |

Data warnings:
- keltner_breakout@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
