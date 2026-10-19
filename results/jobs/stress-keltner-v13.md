# JOB stress-keltner-v13 | backtest | keltner_breakout@v13 | 2026-10-19 02:11 UTC | 20 runs in 128s
Q: Does keltner_breakout@v13 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v13 | base | 5Y | 987 | +162.2 | +0.164 ±0.091 | screen ✓ |
| keltner_breakout@v13 | base | 10Y | 1721 | +238.8 | +0.139 ±0.068 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v13 | base | BTCUSD | H1 | 5Y | 131 | +36.8 | +0.281 ±0.318 | 1.561 | 14.0 |  |
| keltner_breakout@v13 | base | BTCUSD | H1 | 10Y | 232 | +65.4 | +0.282 ±0.233 | 1.541 | 14.0 | ! |
| keltner_breakout@v13 | base | BTCUSD | H4 | 5Y | 44 | +29.8 | +0.677 ±0.566 | 2.303 | 3.3 | n<100 |
| keltner_breakout@v13 | base | BTCUSD | H4 | 10Y | 92 | +42.4 | +0.461 ±0.341 | 1.907 | 9.0 | n<100 ! |
| keltner_breakout@v13 | base | XAUUSD | H1 | 5Y | 183 | +28.8 | +0.157 ±0.193 | 1.326 | 18.1 |  |
| keltner_breakout@v13 | base | XAUUSD | H1 | 10Y | 282 | +59.4 | +0.211 ±0.175 | 1.419 | 19.8 |  |
| keltner_breakout@v13 | base | XAUUSD | H4 | 5Y | 79 | +12.0 | +0.152 ±0.244 | 1.417 | 7.2 | n<100 |
| keltner_breakout@v13 | base | XAUUSD | H4 | 10Y | 113 | +24.6 | +0.218 ±0.241 | 1.53 | 9.2 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 5Y | 204 | +29.2 | +0.143 ±0.208 | 1.265 | 22.1 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 10Y | 380 | +32.1 | +0.084 ±0.138 | 1.16 | 22.1 |  |
| keltner_breakout@v13 | base | NAS100 | H4 | 5Y | 71 | +8.1 | +0.114 ±0.236 | 1.276 | 9.1 | n<100 |
| keltner_breakout@v13 | base | NAS100 | H4 | 10Y | 129 | +7.1 | +0.055 ±0.169 | 1.127 | 9.1 |  |
| keltner_breakout@v13 | base | XTIUSD | H1 | 5Y | 18 | -6.6 | -0.368 ±0.304 | 0.305 | 7.6 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H1 | 10Y | 110 | -33.2 | -0.302 ±0.174 | 0.51 | 33.4 | ! |
| keltner_breakout@v13 | base | XTIUSD | H4 | 5Y | 4 | -2.8 | -0.704 ±0.308 | 0.0 | 2.8 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H4 | 10Y | 36 | -16.1 | -0.449 ±0.231 | 0.312 | 17.4 | n<100 ! |
| keltner_breakout@v13 | base | GER40 | H1 | 5Y | 184 | +25.2 | +0.137 ±0.217 | 1.259 | 14.1 |  |
| keltner_breakout@v13 | base | GER40 | H1 | 10Y | 256 | +45.8 | +0.179 ±0.185 | 1.335 | 14.1 |  |
| keltner_breakout@v13 | base | GER40 | H4 | 5Y | 69 | +1.7 | +0.025 ±0.265 | 1.048 | 7.9 | n<100 |
| keltner_breakout@v13 | base | GER40 | H4 | 10Y | 91 | +11.3 | +0.124 ±0.229 | 1.266 | 7.9 | n<100 |

Data warnings:
- keltner_breakout@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
