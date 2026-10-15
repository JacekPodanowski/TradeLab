# JOB keltner-d1-new-markets | backtest | keltner_d1_trend@v1 | 2026-10-15 13:47 UTC | 45 runs in 72s
Q: Does keltner_d1_trend@v1's daily band break earn on the 15 symbols it doesn't trade yet?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | 3Y | 205 | +14.6 | +0.071 ±0.225 |  |
| keltner_d1_trend@v1 | base | 5Y | 303 | +13.9 | +0.046 ±0.165 |  |
| keltner_d1_trend@v1 | base | 10Y | 542 | +8.7 | +0.016 ±0.113 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | EURUSD | H4 | 3Y | 14 | -2.0 | -0.142 ±0.249 | 0.569 | 2.5 | n<100 |
| keltner_d1_trend@v1 | base | EURUSD | H4 | 5Y | 20 | -2.4 | -0.121 ±0.220 | 0.624 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | EURUSD | H4 | 10Y | 41 | -4.1 | -0.101 ±0.218 | 0.752 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | GBPUSD | H4 | 3Y | 18 | -3.8 | -0.209 ±0.187 | 0.35 | 4.2 | n<100 |
| keltner_d1_trend@v1 | base | GBPUSD | H4 | 5Y | 22 | -4.3 | -0.195 ±0.166 | 0.356 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | GBPUSD | H4 | 10Y | 47 | -12.1 | -0.257 ±0.154 | 0.388 | 12.5 | n<100 |
| keltner_d1_trend@v1 | base | AUDUSD | H4 | 3Y | 12 | -2.0 | -0.169 ±0.405 | 0.577 | 4.8 | n<100 |
| keltner_d1_trend@v1 | base | AUDUSD | H4 | 5Y | 18 | -4.5 | -0.250 ±0.276 | 0.381 | 7.3 | n<100 |
| keltner_d1_trend@v1 | base | AUDUSD | H4 | 10Y | 35 | -2.6 | -0.075 ±0.273 | 0.816 | 8.1 | n<100 |
| keltner_d1_trend@v1 | base | USDCAD | H4 | 3Y | 14 | -0.2 | -0.015 ±0.552 | 0.967 | 4.3 | n<100 |
| keltner_d1_trend@v1 | base | USDCAD | H4 | 5Y | 25 | -1.0 | -0.038 ±0.358 | 0.911 | 4.3 | n<100 |
| keltner_d1_trend@v1 | base | USDCAD | H4 | 10Y | 41 | -0.1 | -0.003 ±0.336 | 0.993 | 4.3 | n<100 |
| keltner_d1_trend@v1 | base | USDCHF | H4 | 3Y | 8 | -0.9 | -0.117 ±0.457 | 0.706 | 1.8 | n<100 |
| keltner_d1_trend@v1 | base | USDCHF | H4 | 5Y | 17 | -2.0 | -0.117 ±0.377 | 0.721 | 2.8 | n<100 |
| keltner_d1_trend@v1 | base | USDCHF | H4 | 10Y | 30 | -1.3 | -0.045 ±0.297 | 0.891 | 2.8 | n<100 |
| keltner_d1_trend@v1 | base | NZDUSD | H4 | 3Y | 11 | -1.6 | -0.148 ±0.384 | 0.614 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | NZDUSD | H4 | 5Y | 18 | -4.5 | -0.253 ±0.278 | 0.434 | 5.8 | n<100 |
| keltner_d1_trend@v1 | base | NZDUSD | H4 | 10Y | 40 | -6.6 | -0.166 ±0.216 | 0.635 | 9.1 | n<100 |
| keltner_d1_trend@v1 | base | EURJPY | H4 | 3Y | 16 | -2.6 | -0.162 ±0.360 | 0.645 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | EURJPY | H4 | 5Y | 25 | -3.5 | -0.142 ±0.261 | 0.658 | 5.8 | n<100 |
| keltner_d1_trend@v1 | base | EURJPY | H4 | 10Y | 42 | -2.4 | -0.058 ±0.219 | 0.852 | 8.6 | n<100 |
| keltner_d1_trend@v1 | base | GBPJPY | H4 | 3Y | 17 | -5.6 | -0.330 ±0.292 | 0.34 | 8.1 | n<100 |
| keltner_d1_trend@v1 | base | GBPJPY | H4 | 5Y | 27 | -6.0 | -0.224 ±0.259 | 0.519 | 9.6 | n<100 |
| keltner_d1_trend@v1 | base | GBPJPY | H4 | 10Y | 47 | -4.2 | -0.089 ±0.224 | 0.785 | 9.6 | n<100 |
| keltner_d1_trend@v1 | base | XTIUSD | H4 | 3Y | 11 | +4.2 | +0.378 ±0.991 | 2.152 | 3.0 | n<100 |
| keltner_d1_trend@v1 | base | XTIUSD | H4 | 5Y | 14 | +13.1 | +0.934 ±1.125 | 4.623 | 3.0 | n<100 |
| keltner_d1_trend@v1 | base | XTIUSD | H4 | 10Y | 28 | +19.2 | +0.686 ±0.626 | 3.344 | 3.0 | n<100 ! |
| keltner_d1_trend@v1 | base | XNGUSD | H4 | 3Y | 16 | +1.7 | +0.109 ±0.633 | 1.244 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XNGUSD | H4 | 5Y | 27 | +3.6 | +0.134 ±0.441 | 1.32 | 5.8 | n<100 |
| keltner_d1_trend@v1 | base | XNGUSD | H4 | 10Y | 43 | -2.8 | -0.064 ±0.317 | 0.87 | 8.1 | n<100 ! |
| keltner_d1_trend@v1 | base | SOLUSD | H4 | 3Y | 20 | +6.9 | +0.344 ±1.075 | 1.717 | 3.9 | n<100 |
| keltner_d1_trend@v1 | base | SOLUSD | H4 | 5Y | 22 | +7.2 | +0.328 ±0.982 | 1.687 | 3.9 | n<100 ! |
| keltner_d1_trend@v1 | base | SOLUSD | H4 | 10Y | 22 | +7.2 | +0.328 ±0.982 | 1.687 | 3.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XRPUSD | H4 | 3Y | 11 | +19.6 | +1.786 ±3.092 | 5.526 | 2.5 | n<100 |
| keltner_d1_trend@v1 | base | XRPUSD | H4 | 5Y | 20 | +20.3 | +1.016 ±1.727 | 3.321 | 6.0 | n<100 |
| keltner_d1_trend@v1 | base | XRPUSD | H4 | 10Y | 39 | +27.7 | +0.711 ±1.082 | 2.28 | 6.7 | n<100 ! |
| keltner_d1_trend@v1 | base | XMRUSD | H4 | 3Y | 7 | -4.0 | -0.570 ±0.641 | 0.305 | 4.7 | n<100 ! |
| keltner_d1_trend@v1 | base | XMRUSD | H4 | 5Y | 7 | -4.0 | -0.570 ±0.641 | 0.305 | 4.7 | n<100 ! |
| keltner_d1_trend@v1 | base | XMRUSD | H4 | 10Y | 7 | -4.0 | -0.570 ±0.641 | 0.305 | 4.7 | n<100 ! |
| keltner_d1_trend@v1 | base | UK100 | H4 | 3Y | 15 | +0.2 | +0.011 ±0.400 | 1.031 | 2.6 | n<100 |
| keltner_d1_trend@v1 | base | UK100 | H4 | 5Y | 21 | -1.5 | -0.074 ±0.308 | 0.81 | 4.3 | n<100 |
| keltner_d1_trend@v1 | base | UK100 | H4 | 10Y | 42 | -9.5 | -0.227 ±0.180 | 0.452 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base | JP225 | H4 | 3Y | 15 | +4.8 | +0.321 ±0.580 | 2.428 | 2.4 | n<100 |
| keltner_d1_trend@v1 | base | JP225 | H4 | 5Y | 20 | +3.5 | +0.175 ±0.459 | 1.62 | 2.4 | n<100 |
| keltner_d1_trend@v1 | base | JP225 | H4 | 10Y | 38 | +4.4 | +0.115 ±0.327 | 1.345 | 3.0 | n<100 |

Data warnings:
- keltner_d1_trend@v1|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_d1_trend@v1|base|XNGUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...)
- keltner_d1_trend@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_d1_trend@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_d1_trend@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- keltner_d1_trend@v1|base|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- keltner_d1_trend@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- keltner_d1_trend@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
