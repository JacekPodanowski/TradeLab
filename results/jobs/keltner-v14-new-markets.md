# JOB keltner-v14-new-markets | backtest | keltner_breakout@v14 | 2026-10-27 08:49 UTC | 56 runs in 774s
Q: Does keltner_breakout v14 (both gates) pay on FX, silver, gas and the other indices?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v14 | base | 5Y | 1536 | -44.4 | -0.029 |  |
| keltner_breakout@v14 | base | 10Y | 2638 | -112.4 | -0.043 ±0.049 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v14 | base | EURUSD | H1 | 5Y | 69 | -1.4 | -0.020 ±0.335 | 0.965 | 13.1 | n<100 |
| keltner_breakout@v14 | base | EURUSD | H1 | 10Y | 135 | -0.5 | -0.004 ±0.243 | 0.993 | 16.9 |  |
| keltner_breakout@v14 | base | EURUSD | H4 | 5Y | 21 | -4.7 | -0.226 ±0.544 | 0.658 | 7.9 | n<100 |
| keltner_breakout@v14 | base | EURUSD | H4 | 10Y | 35 | -1.2 | -0.033 ±0.388 | 0.937 | 7.9 | n<100 |
| keltner_breakout@v14 | base | GBPUSD | H1 | 5Y | 38 | -5.9 | -0.155 ±0.295 | 0.723 | 13.4 | n<100 |
| keltner_breakout@v14 | base | GBPUSD | H1 | 10Y | 108 | -9.8 | -0.091 ±0.206 | 0.834 | 22.1 |  |
| keltner_breakout@v14 | base | GBPUSD | H4 | 5Y | 9 | +3.0 | +0.331 ±0.801 | 1.796 | 3.1 | n<100 |
| keltner_breakout@v14 | base | GBPUSD | H4 | 10Y | 30 | -5.1 | -0.169 ±0.300 | 0.649 | 8.7 | n<100 |
| keltner_breakout@v14 | base | USDJPY | H1 | 5Y | 132 | +41.5 | +0.314 ±0.308 | 1.594 | 12.8 |  |
| keltner_breakout@v14 | base | USDJPY | H1 | 10Y | 155 | +39.4 | +0.254 ±0.269 | 1.478 | 12.8 |  |
| keltner_breakout@v14 | base | USDJPY | H4 | 5Y | 45 | +33.4 | +0.743 ±0.390 | 3.855 | 2.5 | n<100 |
| keltner_breakout@v14 | base | USDJPY | H4 | 10Y | 53 | +27.7 | +0.523 ±0.359 | 2.468 | 6.8 | n<100 |
| keltner_breakout@v14 | base | AUDUSD | H1 | 5Y | 36 | -8.1 | -0.226 ±0.431 | 0.685 | 13.5 | n<100 |
| keltner_breakout@v14 | base | AUDUSD | H1 | 10Y | 59 | -8.3 | -0.141 ±0.329 | 0.789 | 15.9 | n<100 |
| keltner_breakout@v14 | base | AUDUSD | H4 | 5Y | 7 | +3.6 | +0.521 ±1.082 | 2.75 | 1.0 | n<100 |
| keltner_breakout@v14 | base | AUDUSD | H4 | 10Y | 16 | +2.5 | +0.158 ±0.568 | 1.414 | 3.5 | n<100 |
| keltner_breakout@v14 | base | USDCAD | H1 | 5Y | 48 | -7.6 | -0.159 ±0.362 | 0.752 | 13.7 | n<100 |
| keltner_breakout@v14 | base | USDCAD | H1 | 10Y | 70 | -0.0 | -0.001 ±0.361 | 0.999 | 13.7 | n<100 |
| keltner_breakout@v14 | base | USDCAD | H4 | 5Y | 16 | -4.4 | -0.276 ±0.425 | 0.537 | 5.3 | n<100 |
| keltner_breakout@v14 | base | USDCAD | H4 | 10Y | 23 | -3.9 | -0.169 ±0.354 | 0.667 | 6.2 | n<100 |
| keltner_breakout@v14 | base | USDCHF | H1 | 5Y | 22 | -11.6 | -0.528 ±0.365 | 0.292 | 11.6 | n<100 |
| keltner_breakout@v14 | base | USDCHF | H1 | 10Y | 32 | -12.4 | -0.388 ±0.321 | 0.42 | 14.7 | n<100 |
| keltner_breakout@v14 | base | USDCHF | H4 | 5Y | 11 | +0.0 | +0.002 ±0.870 | 1.003 | 6.2 | n<100 |
| keltner_breakout@v14 | base | USDCHF | H4 | 10Y | 12 | -3.1 | -0.261 ±0.776 | 0.662 | 6.2 | n<100 |
| keltner_breakout@v14 | base | NZDUSD | H1 | 5Y | 1 | -1.0 | -1.044 | 0.0 | 1.0 | n<100 |
| keltner_breakout@v14 | base | NZDUSD | H1 | 10Y | 30 | -11.7 | -0.391 ±0.343 | 0.436 | 13.1 | n<100 |
| keltner_breakout@v14 | base | NZDUSD | H4 | 5Y | 1 | -0.1 | -0.052 | 0.0 | 0.1 | n<100 |
| keltner_breakout@v14 | base | NZDUSD | H4 | 10Y | 9 | -4.5 | -0.502 ±0.370 | 0.149 | 4.5 | n<100 |
| keltner_breakout@v14 | base | EURJPY | H1 | 5Y | 130 | -18.5 | -0.142 ±0.186 | 0.753 | 25.5 |  |
| keltner_breakout@v14 | base | EURJPY | H1 | 10Y | 187 | -15.4 | -0.082 ±0.164 | 0.857 | 25.5 |  |
| keltner_breakout@v14 | base | EURJPY | H4 | 5Y | 41 | -12.2 | -0.297 ±0.317 | 0.515 | 16.7 | n<100 |
| keltner_breakout@v14 | base | EURJPY | H4 | 10Y | 58 | -15.0 | -0.258 ±0.259 | 0.55 | 18.8 | n<100 |
| keltner_breakout@v14 | base | GBPJPY | H1 | 5Y | 133 | +4.5 | +0.034 ±0.247 | 1.062 | 13.6 |  |
| keltner_breakout@v14 | base | GBPJPY | H1 | 10Y | 159 | +16.3 | +0.102 ±0.240 | 1.185 | 13.6 |  |
| keltner_breakout@v14 | base | GBPJPY | H4 | 5Y | 43 | -8.6 | -0.201 ±0.333 | 0.646 | 17.2 | n<100 |
| keltner_breakout@v14 | base | GBPJPY | H4 | 10Y | 50 | -0.8 | -0.016 ±0.428 | 0.972 | 17.2 | n<100 |
| keltner_breakout@v14 | base | XAGUSD | H1 | 5Y | 127 | -27.6 | -0.217 ±0.209 | 0.665 | 33.9 |  |
| keltner_breakout@v14 | base | XAGUSD | H1 | 10Y | 175 | -19.0 | -0.108 ±0.219 | 0.833 | 41.8 |  |
| keltner_breakout@v14 | base | XAGUSD | H4 | 5Y | 42 | +6.8 | +0.161 ±0.367 | 1.343 | 4.0 | n<100 |
| keltner_breakout@v14 | base | XAGUSD | H4 | 10Y | 62 | +3.9 | +0.062 ±0.282 | 1.127 | 8.4 | n<100 |
| keltner_breakout@v14 | base | XNGUSD | H1 | 5Y | 66 | -7.6 | -0.115 ±0.300 | 0.8 | 15.4 | n<100 |
| keltner_breakout@v14 | base | XNGUSD | H1 | 10Y | 160 | -40.9 | -0.256 ±0.208 | 0.628 | 52.3 | ! |
| keltner_breakout@v14 | base | XNGUSD | H4 | 5Y | 33 | +1.8 | +0.056 ±0.452 | 1.103 | 9.2 | n<100 |
| keltner_breakout@v14 | base | XNGUSD | H4 | 10Y | 67 | -8.5 | -0.126 ±0.263 | 0.776 | 15.0 | n<100 ! |
| keltner_breakout@v14 | base | UK100 | H1 | 5Y | 87 | -26.8 | -0.309 ±0.226 | 0.511 | 28.0 | n<100 |
| keltner_breakout@v14 | base | UK100 | H1 | 10Y | 157 | -45.1 | -0.287 ±0.158 | 0.539 | 46.3 |  |
| keltner_breakout@v14 | base | UK100 | H4 | 5Y | 25 | -5.1 | -0.205 ±0.341 | 0.626 | 7.3 | n<100 |
| keltner_breakout@v14 | base | UK100 | H4 | 10Y | 36 | -7.6 | -0.212 ±0.266 | 0.589 | 9.7 | n<100 |
| keltner_breakout@v14 | base | JP225 | H1 | 5Y | 114 | +13.6 | +0.120 ±0.248 | 1.227 | 15.5 |  |
| keltner_breakout@v14 | base | JP225 | H1 | 10Y | 236 | +9.1 | +0.039 ±0.174 | 1.069 | 17.0 |  |
| keltner_breakout@v14 | base | JP225 | H4 | 5Y | 47 | +3.2 | +0.068 ±0.320 | 1.15 | 7.0 | n<100 |
| keltner_breakout@v14 | base | JP225 | H4 | 10Y | 87 | +12.6 | +0.144 ±0.250 | 1.335 | 7.0 | n<100 |
| keltner_breakout@v14 | base | US500 | H1 | 5Y | 151 | -13.1 | -0.087 ±0.198 | 0.834 | 29.0 |  |
| keltner_breakout@v14 | base | US500 | H1 | 10Y | 334 | -10.1 | -0.030 ±0.130 | 0.94 | 29.0 |  |
| keltner_breakout@v14 | base | US500 | H4 | 5Y | 41 | +8.4 | +0.205 ±0.360 | 1.475 | 3.4 | n<100 |
| keltner_breakout@v14 | base | US500 | H4 | 10Y | 103 | -0.9 | -0.008 ±0.198 | 0.982 | 13.4 |  |

Data warnings:
- keltner_breakout@v14|base|XNGUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...)
- keltner_breakout@v14|base|XNGUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...)
