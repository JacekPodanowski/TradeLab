# JOB keltner-v3-new-markets | backtest | keltner_breakout@v3 | 2026-10-13 12:47 UTC | 48 runs in 74s
Q: Does keltner_breakout@v3 earn on XAGUSD, US500, ETHUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, XRPUSD (H1, H4)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base | 3Y | 2636 | -156.2 | -0.059 ±0.051 |  |
| keltner_breakout@v3 | base | 5Y | 4318 | -326.9 | -0.076 ±0.039 |  |
| keltner_breakout@v3 | base | 10Y | 7873 | -655.8 | -0.083 ±0.029 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base | XAGUSD | H1 | 3Y | 251 | -30.9 | -0.123 ±0.156 | 0.804 | 44.3 |  |
| keltner_breakout@v3 | base | XAGUSD | H1 | 5Y | 413 | -86.5 | -0.210 ±0.112 | 0.674 | 99.9 |  |
| keltner_breakout@v3 | base | XAGUSD | H1 | 10Y | 758 | -176.1 | -0.232 ±0.091 | 0.652 | 206.1 |  |
| keltner_breakout@v3 | base | XAGUSD | H4 | 3Y | 97 | +8.1 | +0.084 ±0.246 | 1.168 | 13.6 | n<100 |
| keltner_breakout@v3 | base | XAGUSD | H4 | 5Y | 144 | -8.2 | -0.057 ±0.185 | 0.894 | 22.4 |  |
| keltner_breakout@v3 | base | XAGUSD | H4 | 10Y | 256 | -25.3 | -0.099 ±0.145 | 0.825 | 46.1 |  |
| keltner_breakout@v3 | base | US500 | H1 | 3Y | 279 | -14.0 | -0.050 ±0.140 | 0.906 | 38.9 |  |
| keltner_breakout@v3 | base | US500 | H1 | 5Y | 451 | +7.2 | +0.016 ±0.114 | 1.031 | 38.9 |  |
| keltner_breakout@v3 | base | US500 | H1 | 10Y | 877 | -41.5 | -0.047 ±0.079 | 0.912 | 51.6 |  |
| keltner_breakout@v3 | base | US500 | H4 | 3Y | 101 | +3.9 | +0.038 ±0.200 | 1.083 | 9.1 |  |
| keltner_breakout@v3 | base | US500 | H4 | 5Y | 159 | +4.1 | +0.026 ±0.155 | 1.055 | 9.4 |  |
| keltner_breakout@v3 | base | US500 | H4 | 10Y | 313 | -31.5 | -0.101 ±0.102 | 0.799 | 37.6 |  |
| keltner_breakout@v3 | base | ETHUSD | H1 | 3Y | 236 | +24.8 | +0.105 ±0.208 | 1.179 | 21.2 |  |
| keltner_breakout@v3 | base | ETHUSD | H1 | 5Y | 388 | +42.5 | +0.109 ±0.151 | 1.195 | 21.2 |  |
| keltner_breakout@v3 | base | ETHUSD | H1 | 10Y | 595 | +11.2 | +0.019 ±0.121 | 1.03 | 63.6 | ! |
| keltner_breakout@v3 | base | ETHUSD | H4 | 3Y | 81 | +19.5 | +0.241 ±0.327 | 1.44 | 7.7 | n<100 |
| keltner_breakout@v3 | base | ETHUSD | H4 | 5Y | 136 | +33.8 | +0.249 ±0.236 | 1.496 | 7.7 |  |
| keltner_breakout@v3 | base | ETHUSD | H4 | 10Y | 219 | +47.8 | +0.218 ±0.196 | 1.403 | 16.4 | ! |
| keltner_breakout@v3 | base | EURUSD | H1 | 3Y | 243 | +17.0 | +0.070 ±0.198 | 1.124 | 26.3 |  |
| keltner_breakout@v3 | base | EURUSD | H1 | 5Y | 402 | -7.8 | -0.019 ±0.140 | 0.966 | 46.8 |  |
| keltner_breakout@v3 | base | EURUSD | H1 | 10Y | 816 | -16.7 | -0.020 ±0.096 | 0.964 | 67.7 |  |
| keltner_breakout@v3 | base | EURUSD | H4 | 3Y | 89 | -20.8 | -0.234 ±0.246 | 0.637 | 25.6 | n<100 |
| keltner_breakout@v3 | base | EURUSD | H4 | 5Y | 136 | -31.7 | -0.233 ±0.192 | 0.631 | 35.3 |  |
| keltner_breakout@v3 | base | EURUSD | H4 | 10Y | 268 | -44.2 | -0.165 ±0.136 | 0.725 | 47.1 |  |
| keltner_breakout@v3 | base | GBPUSD | H1 | 3Y | 245 | -10.0 | -0.041 ±0.168 | 0.931 | 38.9 |  |
| keltner_breakout@v3 | base | GBPUSD | H1 | 5Y | 408 | -46.5 | -0.114 ±0.118 | 0.808 | 71.1 |  |
| keltner_breakout@v3 | base | GBPUSD | H1 | 10Y | 814 | -43.7 | -0.054 ±0.090 | 0.907 | 72.3 |  |
| keltner_breakout@v3 | base | GBPUSD | H4 | 3Y | 80 | -0.2 | -0.003 ±0.250 | 0.994 | 6.8 | n<100 |
| keltner_breakout@v3 | base | GBPUSD | H4 | 5Y | 128 | -19.9 | -0.155 ±0.174 | 0.723 | 23.4 |  |
| keltner_breakout@v3 | base | GBPUSD | H4 | 10Y | 262 | -32.2 | -0.123 ±0.122 | 0.769 | 35.7 |  |
| keltner_breakout@v3 | base | USDJPY | H1 | 3Y | 259 | +14.2 | +0.055 ±0.165 | 1.1 | 17.8 |  |
| keltner_breakout@v3 | base | USDJPY | H1 | 5Y | 429 | +58.0 | +0.135 ±0.143 | 1.25 | 19.8 |  |
| keltner_breakout@v3 | base | USDJPY | H1 | 10Y | 803 | +72.6 | +0.090 ±0.103 | 1.162 | 29.9 |  |
| keltner_breakout@v3 | base | USDJPY | H4 | 3Y | 85 | +6.4 | +0.075 ±0.201 | 1.182 | 10.2 | n<100 |
| keltner_breakout@v3 | base | USDJPY | H4 | 5Y | 143 | +28.3 | +0.198 ±0.187 | 1.48 | 10.2 |  |
| keltner_breakout@v3 | base | USDJPY | H4 | 10Y | 274 | +41.6 | +0.152 ±0.133 | 1.359 | 18.3 |  |
| keltner_breakout@v3 | base | AUDUSD | H1 | 3Y | 243 | -63.6 | -0.262 ±0.136 | 0.591 | 76.9 |  |
| keltner_breakout@v3 | base | AUDUSD | H1 | 5Y | 407 | -90.4 | -0.222 ±0.109 | 0.646 | 104.5 |  |
| keltner_breakout@v3 | base | AUDUSD | H1 | 10Y | 790 | -108.4 | -0.137 ±0.087 | 0.773 | 118.9 |  |
| keltner_breakout@v3 | base | AUDUSD | H4 | 3Y | 71 | -12.0 | -0.169 ±0.244 | 0.716 | 21.8 | n<100 |
| keltner_breakout@v3 | base | AUDUSD | H4 | 5Y | 109 | -19.4 | -0.178 ±0.186 | 0.686 | 31.1 |  |
| keltner_breakout@v3 | base | AUDUSD | H4 | 10Y | 225 | -29.1 | -0.129 ±0.132 | 0.757 | 40.3 |  |
| keltner_breakout@v3 | base | XRPUSD | H1 | 3Y | 211 | -88.8 | -0.421 ±0.192 | 0.472 | 97.6 |  |
| keltner_breakout@v3 | base | XRPUSD | H1 | 5Y | 355 | -156.9 | -0.442 ±0.145 | 0.445 | 186.3 |  |
| keltner_breakout@v3 | base | XRPUSD | H1 | 10Y | 450 | -224.7 | -0.499 ±0.121 | 0.387 | 237.4 | ! |
| keltner_breakout@v3 | base | XRPUSD | H4 | 3Y | 65 | -9.8 | -0.151 ±0.356 | 0.786 | 27.7 | n<100 |
| keltner_breakout@v3 | base | XRPUSD | H4 | 5Y | 110 | -33.5 | -0.305 ±0.244 | 0.59 | 48.2 |  |
| keltner_breakout@v3 | base | XRPUSD | H4 | 10Y | 153 | -55.6 | -0.363 ±0.200 | 0.521 | 72.6 | ! |

Data warnings:
- keltner_breakout@v3|base|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v3|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v3|base|XRPUSD|H1|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- keltner_breakout@v3|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
