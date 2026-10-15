# JOB auto-placebo-keltner_d1_trend-v1 | placebo | keltner_d1_trend@v1 | 2026-10-15 01:36 UTC | 48 runs in 90s
Q: Does keltner_d1_trend@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | 5Y | 197 | +55.5 | +0.282 ±0.198 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +43.4 | +0.115 ±0.130 | screen ✓ |
| keltner_d1_trend@v1 | flip | 5Y | 317 | -54.9 | -0.173 ±0.080 |  |
| keltner_d1_trend@v1 | flip | 10Y | 603 | -106.9 | -0.177 ±0.059 |  |
| keltner_d1_trend@v1 | anytime | 5Y | 1843 | +1309.4 | +0.710 ±0.704 | screen ✓ |
| keltner_d1_trend@v1 | anytime | 10Y | 3544 | +905.7 | +0.256 ±0.381 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | 5Y | 195 (2 + 122 unpaired) | +0.290 | -0.200 | +0.043 | +0.180 | 0.003 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v1 | 10Y | 375 (2 + 228 unpaired) | +0.119 | -0.216 | -0.047 | +0.041 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 (timing) | 5Y | 197 | 1843 | +0.281 | +0.711 | +0.372 | +3.808 | 0.542 | no better than any moment its filters allow |
| keltner_d1_trend@v1 (timing) | 10Y | 377 | 3544 | +0.115 | +0.256 | +0.071 | +1.756 | 0.465 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 5Y | 24 | +1.9 | +0.078 ±0.334 | 1.242 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 10Y | 51 | -5.9 | -0.116 ±0.199 | 0.706 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 5Y | 20 | +2.0 | +0.100 ±0.451 | 1.244 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 10Y | 45 | -5.4 | -0.119 ±0.242 | 0.74 | 9.8 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 5Y | 21 | +2.2 | +0.106 ±0.364 | 1.345 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 10Y | 47 | -6.3 | -0.134 ±0.284 | 0.702 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 10Y | 44 | +6.6 | +0.151 ±0.462 | 1.345 | 5.7 | n<100 |
| keltner_d1_trend@v1 | flip | BTCUSD | H4 | 5Y | 44 | -11.1 | -0.253 ±0.220 | 0.545 | 14.4 | n<100 |
| keltner_d1_trend@v1 | flip | BTCUSD | H4 | 10Y | 87 | -31.4 | -0.361 ±0.167 | 0.441 | 34.2 | n<100 ! |
| keltner_d1_trend@v1 | flip | XAUUSD | H4 | 5Y | 44 | -9.7 | -0.220 ±0.228 | 0.614 | 11.0 | n<100 |
| keltner_d1_trend@v1 | flip | XAUUSD | H4 | 10Y | 83 | -13.2 | -0.159 ±0.163 | 0.694 | 17.8 | n<100 |
| keltner_d1_trend@v1 | flip | NAS100 | H4 | 5Y | 36 | -7.0 | -0.195 ±0.215 | 0.582 | 9.0 | n<100 |
| keltner_d1_trend@v1 | flip | NAS100 | H4 | 10Y | 77 | -12.8 | -0.167 ±0.157 | 0.65 | 14.6 | n<100 |
| keltner_d1_trend@v1 | flip | GER40 | H4 | 5Y | 32 | -2.0 | -0.062 ±0.262 | 0.862 | 5.4 | n<100 |
| keltner_d1_trend@v1 | flip | GER40 | H4 | 10Y | 64 | +2.9 | +0.045 ±0.181 | 1.122 | 5.5 | n<100 |
| keltner_d1_trend@v1 | flip | US500 | H4 | 5Y | 34 | -7.3 | -0.215 ±0.239 | 0.569 | 9.4 | n<100 |
| keltner_d1_trend@v1 | flip | US500 | H4 | 10Y | 70 | -8.3 | -0.119 ±0.165 | 0.731 | 10.0 | n<100 |
| keltner_d1_trend@v1 | flip | XAGUSD | H4 | 5Y | 34 | -4.8 | -0.142 ±0.229 | 0.683 | 7.8 | n<100 |
| keltner_d1_trend@v1 | flip | XAGUSD | H4 | 10Y | 69 | -8.4 | -0.122 ±0.169 | 0.734 | 10.9 | n<100 |
| keltner_d1_trend@v1 | flip | ETHUSD | H4 | 5Y | 47 | -10.4 | -0.221 ±0.208 | 0.581 | 13.7 | n<100 |
| keltner_d1_trend@v1 | flip | ETHUSD | H4 | 10Y | 87 | -31.3 | -0.360 ±0.158 | 0.412 | 34.6 | n<100 ! |
| keltner_d1_trend@v1 | flip | USDJPY | H4 | 5Y | 46 | -2.5 | -0.055 ±0.217 | 0.874 | 9.5 | n<100 |
| keltner_d1_trend@v1 | flip | USDJPY | H4 | 10Y | 66 | -4.3 | -0.065 ±0.174 | 0.847 | 10.3 | n<100 |
| keltner_d1_trend@v1 | anytime | BTCUSD | H4 | 5Y | 224 | +349.8 | +1.562 ±2.319 | 2.662 | 56.7 |  |
| keltner_d1_trend@v1 | anytime | BTCUSD | H4 | 10Y | 374 | +390.4 | +1.044 ±1.430 | 2.02 | 68.1 | ! |
| keltner_d1_trend@v1 | anytime | XAUUSD | H4 | 5Y | 266 | +67.2 | +0.253 ±0.640 | 1.259 | 75.8 |  |
| keltner_d1_trend@v1 | anytime | XAUUSD | H4 | 10Y | 521 | +37.4 | +0.072 ±0.420 | 1.07 | 131.7 |  |
| keltner_d1_trend@v1 | anytime | NAS100 | H4 | 5Y | 196 | +74.3 | +0.379 ±0.751 | 1.434 | 55.5 |  |
| keltner_d1_trend@v1 | anytime | NAS100 | H4 | 10Y | 392 | -24.2 | -0.062 ±0.408 | 0.934 | 107.1 |  |
| keltner_d1_trend@v1 | anytime | GER40 | H4 | 5Y | 268 | -27.4 | -0.102 ±0.441 | 0.889 | 76.1 |  |
| keltner_d1_trend@v1 | anytime | GER40 | H4 | 10Y | 520 | -129.3 | -0.249 ±0.282 | 0.735 | 183.3 |  |
| keltner_d1_trend@v1 | anytime | US500 | H4 | 5Y | 201 | +103.5 | +0.515 ±1.281 | 1.558 | 49.5 |  |
| keltner_d1_trend@v1 | anytime | US500 | H4 | 10Y | 422 | +3.7 | +0.009 ±0.632 | 1.009 | 112.5 |  |
| keltner_d1_trend@v1 | anytime | XAGUSD | H4 | 5Y | 247 | +32.0 | +0.130 ±1.095 | 1.123 | 134.3 |  |
| keltner_d1_trend@v1 | anytime | XAGUSD | H4 | 10Y | 501 | -81.5 | -0.163 ±0.619 | 0.854 | 283.0 |  |
| keltner_d1_trend@v1 | anytime | ETHUSD | H4 | 5Y | 221 | -5.4 | -0.024 ±0.528 | 0.974 | 57.3 |  |
| keltner_d1_trend@v1 | anytime | ETHUSD | H4 | 10Y | 364 | -17.5 | -0.048 ±0.521 | 0.958 | 144.7 | ! |
| keltner_d1_trend@v1 | anytime | USDJPY | H4 | 5Y | 220 | +715.4 | +3.252 ±4.970 | 4.292 | 58.9 |  |
| keltner_d1_trend@v1 | anytime | USDJPY | H4 | 10Y | 450 | +726.7 | +1.615 ±2.469 | 2.526 | 147.9 |  |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
