# JOB auto-placebo-keltner_d1_trend-v3 | placebo | keltner_d1_trend@v3 | 2026-10-16 12:44 UTC | 48 runs in 340s
Q: Does keltner_d1_trend@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | base | 5Y | 152 | +46.3 | +0.305 ±0.244 | screen ✓ |
| keltner_d1_trend@v3 | base | 10Y | 288 | +40.1 | +0.139 ±0.155 | screen ✓ |
| keltner_d1_trend@v3 | flip | 5Y | 241 | -39.7 | -0.165 ±0.092 |  |
| keltner_d1_trend@v3 | flip | 10Y | 454 | -72.6 | -0.160 ±0.068 |  |
| keltner_d1_trend@v3 | anytime | 5Y | 1263 | +1314.3 | +1.041 ±1.003 | screen ✓ |
| keltner_d1_trend@v3 | anytime | 10Y | 2407 | +1087.7 | +0.452 ±0.541 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | 5Y | 150 (2 + 91 unpaired) | +0.322 | -0.184 | +0.072 | +0.237 | 0.005 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v3 | 10Y | 286 (2 + 168 unpaired) | +0.147 | -0.203 | -0.028 | +0.080 | 0.004 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 (timing) | 5Y | 152 | 1263 | +0.321 | +0.049 | +0.036 | +0.221 | 0.004 | beats any moment |
| keltner_d1_trend@v3 (timing) | 10Y | 288 | 2407 | +0.190 | +0.026 | +0.023 | +0.141 | 0.011 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 5Y | 16 | +12.6 | +0.785 ±1.008 | 3.139 | 2.0 | n<100 |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 10Y | 33 | +19.6 | +0.593 ±0.604 | 2.553 | 4.2 | n<100 ! |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 5Y | 26 | +7.0 | +0.269 ±0.564 | 1.593 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 10Y | 38 | +10.5 | +0.277 ±0.437 | 1.623 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 10Y | 43 | -4.6 | -0.107 ±0.222 | 0.728 | 8.2 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 5Y | 16 | +1.1 | +0.068 ±0.534 | 1.156 | 3.3 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 10Y | 34 | -4.5 | -0.132 ±0.293 | 0.721 | 8.9 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 10Y | 41 | -4.4 | -0.108 ±0.324 | 0.769 | 11.4 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 5Y | 16 | +11.6 | +0.727 ±1.065 | 3.065 | 2.5 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 10Y | 31 | +11.6 | +0.376 ±0.642 | 1.848 | 5.9 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 5Y | 17 | +1.4 | +0.084 ±0.619 | 1.177 | 2.8 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 10Y | 34 | +5.7 | +0.168 ±0.421 | 1.358 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 5Y | 27 | +6.8 | +0.250 ±0.689 | 1.568 | 4.0 | n<100 |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 10Y | 34 | +6.2 | +0.183 ±0.558 | 1.43 | 4.0 | n<100 |
| keltner_d1_trend@v3 | flip | BTCUSD | H4 | 5Y | 29 | -6.8 | -0.234 ±0.268 | 0.566 | 9.1 | n<100 |
| keltner_d1_trend@v3 | flip | BTCUSD | H4 | 10Y | 60 | -16.9 | -0.281 ±0.195 | 0.517 | 18.3 | n<100 ! |
| keltner_d1_trend@v3 | flip | XAUUSD | H4 | 5Y | 42 | -7.2 | -0.171 ±0.238 | 0.688 | 9.0 | n<100 |
| keltner_d1_trend@v3 | flip | XAUUSD | H4 | 10Y | 65 | -11.3 | -0.175 ±0.189 | 0.677 | 12.3 | n<100 |
| keltner_d1_trend@v3 | flip | NAS100 | H4 | 5Y | 30 | -7.0 | -0.235 ±0.237 | 0.523 | 9.1 | n<100 |
| keltner_d1_trend@v3 | flip | NAS100 | H4 | 10Y | 64 | -9.2 | -0.144 ±0.173 | 0.689 | 11.4 | n<100 |
| keltner_d1_trend@v3 | flip | GER40 | H4 | 5Y | 25 | -0.9 | -0.036 ±0.301 | 0.919 | 5.4 | n<100 |
| keltner_d1_trend@v3 | flip | GER40 | H4 | 10Y | 49 | +0.7 | +0.015 ±0.202 | 1.037 | 5.4 | n<100 |
| keltner_d1_trend@v3 | flip | US500 | H4 | 5Y | 25 | -6.4 | -0.257 ±0.295 | 0.535 | 8.8 | n<100 |
| keltner_d1_trend@v3 | flip | US500 | H4 | 10Y | 62 | -6.5 | -0.104 ±0.180 | 0.766 | 9.5 | n<100 |
| keltner_d1_trend@v3 | flip | XAGUSD | H4 | 5Y | 24 | -5.7 | -0.239 ±0.273 | 0.526 | 5.9 | n<100 |
| keltner_d1_trend@v3 | flip | XAGUSD | H4 | 10Y | 46 | -8.1 | -0.175 ±0.207 | 0.642 | 10.2 | n<100 |
| keltner_d1_trend@v3 | flip | ETHUSD | H4 | 5Y | 25 | -2.1 | -0.085 ±0.286 | 0.811 | 7.5 | n<100 |
| keltner_d1_trend@v3 | flip | ETHUSD | H4 | 10Y | 58 | -18.5 | -0.319 ±0.208 | 0.48 | 21.5 | n<100 ! |
| keltner_d1_trend@v3 | flip | USDJPY | H4 | 5Y | 41 | -3.5 | -0.085 ±0.226 | 0.807 | 8.5 | n<100 |
| keltner_d1_trend@v3 | flip | USDJPY | H4 | 10Y | 50 | -2.8 | -0.055 ±0.197 | 0.864 | 8.6 | n<100 |
| keltner_d1_trend@v3 | anytime | BTCUSD | H4 | 5Y | 146 | +359.1 | +2.460 ±3.533 | 3.619 | 34.8 |  |
| keltner_d1_trend@v3 | anytime | BTCUSD | H4 | 10Y | 240 | +399.1 | +1.663 ±2.183 | 2.735 | 36.0 | ! |
| keltner_d1_trend@v3 | anytime | XAUUSD | H4 | 5Y | 205 | +68.3 | +0.333 ±0.746 | 1.349 | 56.6 |  |
| keltner_d1_trend@v3 | anytime | XAUUSD | H4 | 10Y | 347 | +34.7 | +0.100 ±0.541 | 1.099 | 105.9 |  |
| keltner_d1_trend@v3 | anytime | NAS100 | H4 | 5Y | 162 | +66.6 | +0.411 ±0.871 | 1.472 | 55.5 |  |
| keltner_d1_trend@v3 | anytime | NAS100 | H4 | 10Y | 325 | -26.4 | -0.081 ±0.451 | 0.912 | 93.3 |  |
| keltner_d1_trend@v3 | anytime | GER40 | H4 | 5Y | 169 | +8.4 | +0.050 ±0.623 | 1.054 | 40.3 |  |
| keltner_d1_trend@v3 | anytime | GER40 | H4 | 10Y | 384 | -135.5 | -0.353 ±0.293 | 0.622 | 185.5 |  |
| keltner_d1_trend@v3 | anytime | US500 | H4 | 5Y | 131 | -33.6 | -0.257 ±0.638 | 0.727 | 49.5 |  |
| keltner_d1_trend@v3 | anytime | US500 | H4 | 10Y | 331 | -78.5 | -0.237 ±0.350 | 0.749 | 82.0 |  |
| keltner_d1_trend@v3 | anytime | XAGUSD | H4 | 5Y | 154 | +87.7 | +0.570 ±1.743 | 1.55 | 73.3 |  |
| keltner_d1_trend@v3 | anytime | XAGUSD | H4 | 10Y | 306 | +36.8 | +0.120 ±0.979 | 1.111 | 140.1 |  |
| keltner_d1_trend@v3 | anytime | ETHUSD | H4 | 5Y | 121 | +14.2 | +0.117 ±0.879 | 1.123 | 30.4 |  |
| keltner_d1_trend@v3 | anytime | ETHUSD | H4 | 10Y | 229 | +58.7 | +0.256 ±0.785 | 1.24 | 67.3 | ! |
| keltner_d1_trend@v3 | anytime | USDJPY | H4 | 5Y | 175 | +743.6 | +4.249 ±6.244 | 5.345 | 60.7 |  |
| keltner_d1_trend@v3 | anytime | USDJPY | H4 | 10Y | 245 | +798.9 | +3.261 ±4.499 | 4.232 | 104.4 |  |

Data warnings:
- keltner_d1_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
