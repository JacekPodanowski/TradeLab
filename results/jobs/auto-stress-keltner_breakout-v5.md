# JOB auto-stress-keltner_breakout-v5 | backtest | keltner_breakout@v5 | 2026-10-14 01:33 UTC | 20 runs in 46s
Q: Does keltner_breakout@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v5 | base | 5Y | 3088 | +97.8 | +0.032 ±0.060 | screen ✓ |
| keltner_breakout@v5 | base | 10Y | 5664 | -81.8 | -0.014 ±0.044 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v5 | base | BTCUSD | H1 | 5Y | 435 | +11.6 | +0.027 ±0.185 | 1.038 | 28.9 |  |
| keltner_breakout@v5 | base | BTCUSD | H1 | 10Y | 704 | -42.4 | -0.060 ±0.147 | 0.921 | 77.9 | ! |
| keltner_breakout@v5 | base | BTCUSD | H4 | 5Y | 124 | +66.0 | +0.532 ±0.441 | 1.899 | 8.9 |  |
| keltner_breakout@v5 | base | BTCUSD | H4 | 10Y | 237 | +93.5 | +0.394 ±0.292 | 1.616 | 16.2 | ! |
| keltner_breakout@v5 | base | XAUUSD | H1 | 5Y | 497 | +5.9 | +0.012 ±0.150 | 1.018 | 85.2 |  |
| keltner_breakout@v5 | base | XAUUSD | H1 | 10Y | 902 | +7.1 | +0.008 ±0.115 | 1.011 | 94.5 |  |
| keltner_breakout@v5 | base | XAUUSD | H4 | 5Y | 172 | +18.8 | +0.109 ±0.222 | 1.196 | 28.7 |  |
| keltner_breakout@v5 | base | XAUUSD | H4 | 10Y | 314 | +20.8 | +0.066 ±0.178 | 1.111 | 33.4 |  |
| keltner_breakout@v5 | base | NAS100 | H1 | 5Y | 474 | +67.4 | +0.142 ±0.155 | 1.234 | 50.3 |  |
| keltner_breakout@v5 | base | NAS100 | H1 | 10Y | 967 | -10.3 | -0.011 ±0.097 | 0.983 | 89.6 |  |
| keltner_breakout@v5 | base | NAS100 | H4 | 5Y | 176 | +24.4 | +0.138 ±0.190 | 1.28 | 15.8 |  |
| keltner_breakout@v5 | base | NAS100 | H4 | 10Y | 355 | -13.5 | -0.038 ±0.124 | 0.932 | 40.7 |  |
| keltner_breakout@v5 | base | XTIUSD | H1 | 5Y | 506 | -153.2 | -0.303 ±0.113 | 0.596 | 158.4 |  |
| keltner_breakout@v5 | base | XTIUSD | H1 | 10Y | 834 | -207.8 | -0.249 ±0.096 | 0.667 | 218.4 | ! |
| keltner_breakout@v5 | base | XTIUSD | H4 | 5Y | 145 | -18.4 | -0.127 ±0.262 | 0.804 | 40.8 |  |
| keltner_breakout@v5 | base | XTIUSD | H4 | 10Y | 256 | -36.1 | -0.141 ±0.181 | 0.791 | 60.7 | ! |
| keltner_breakout@v5 | base | GER40 | H1 | 5Y | 423 | +46.7 | +0.111 ±0.175 | 1.173 | 23.3 |  |
| keltner_breakout@v5 | base | GER40 | H1 | 10Y | 832 | +40.6 | +0.049 ±0.121 | 1.073 | 61.5 |  |
| keltner_breakout@v5 | base | GER40 | H4 | 5Y | 136 | +28.6 | +0.210 ±0.253 | 1.389 | 13.9 |  |
| keltner_breakout@v5 | base | GER40 | H4 | 10Y | 263 | +66.2 | +0.252 ±0.182 | 1.478 | 18.4 |  |

Data warnings:
- keltner_breakout@v5|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
