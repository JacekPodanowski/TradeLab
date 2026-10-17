# JOB auto-placebo-keltner_d1_trend-v4 | placebo | keltner_d1_trend@v4 | 2026-10-17 02:20 UTC | 64 runs in 418s
Q: Does keltner_d1_trend@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | 5Y | 206 | +36.5 | +0.177 ±0.187 | screen ✓ |
| keltner_d1_trend@v4 | base | 10Y | 400 | +21.5 | +0.054 ±0.120 |  |
| keltner_d1_trend@v4 | flip | 5Y | 314 | -37.7 | -0.120 ±0.078 |  |
| keltner_d1_trend@v4 | flip | 10Y | 608 | -89.5 | -0.147 ±0.058 |  |
| keltner_d1_trend@v4 | anytime_long | 5Y | 1263 | +1314.3 | +1.041 ±1.003 | screen ✓ |
| keltner_d1_trend@v4 | anytime_long | 10Y | 2407 | +1087.7 | +0.452 ±0.541 | screen ✓ |
| keltner_d1_trend@v4 | anytime_short | 5Y | 396 | -32.5 | -0.082 ±0.558 |  |
| keltner_d1_trend@v4 | anytime_short | 10Y | 987 | -528.8 | -0.536 ±0.245 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | 5Y | 204 (2 + 110 unpaired) | +0.189 | -0.144 | +0.021 | +0.157 | 0.019 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v4 | 10Y | 397 (3 + 211 unpaired) | +0.061 | -0.196 | -0.070 | +0.019 | 0.006 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 (timing) | 5Y | 206 | 1659 | +0.202 | +0.032 | +0.022 | +0.160 | 0.017 | beats any moment |
| keltner_d1_trend@v4 (timing) | 10Y | 400 | 3394 | +0.085 | +0.000 | +0.002 | +0.085 | 0.051 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 5Y | 25 | +12.7 | +0.509 ±0.691 | 2.279 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 10Y | 45 | +25.4 | +0.565 ±0.490 | 2.509 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 5Y | 34 | +2.9 | +0.086 ±0.440 | 1.184 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 10Y | 51 | +5.2 | +0.102 ±0.334 | 1.228 | 5.5 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 5Y | 25 | +2.7 | +0.108 ±0.330 | 1.337 | 1.9 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 10Y | 51 | -6.5 | -0.128 ±0.198 | 0.684 | 10.4 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 5Y | 21 | -0.0 | -0.001 ±0.418 | 0.999 | 5.1 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 10Y | 48 | -7.3 | -0.152 ±0.218 | 0.649 | 11.6 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 5Y | 20 | +1.6 | +0.078 ±0.385 | 1.234 | 2.5 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 10Y | 49 | -7.0 | -0.142 ±0.276 | 0.69 | 13.9 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 5Y | 21 | +11.8 | +0.564 ±0.822 | 2.666 | 3.6 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 10Y | 50 | +8.5 | +0.170 ±0.423 | 1.386 | 6.7 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 5Y | 29 | -1.5 | -0.050 ±0.392 | 0.892 | 5.3 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 10Y | 54 | -0.7 | -0.012 ±0.296 | 0.976 | 6.8 | n<100 ! |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 5Y | 31 | +6.2 | +0.201 ±0.603 | 1.47 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 10Y | 52 | +3.8 | +0.073 ±0.391 | 1.165 | 6.9 | n<100 |
| keltner_d1_trend@v4 | flip | BTCUSD | H4 | 5Y | 42 | -6.9 | -0.164 ±0.215 | 0.657 | 9.2 | n<100 |
| keltner_d1_trend@v4 | flip | BTCUSD | H4 | 10Y | 78 | -19.9 | -0.256 ±0.166 | 0.536 | 20.2 | n<100 ! |
| keltner_d1_trend@v4 | flip | XAUUSD | H4 | 5Y | 51 | -4.8 | -0.095 ±0.205 | 0.799 | 6.9 | n<100 |
| keltner_d1_trend@v4 | flip | XAUUSD | H4 | 10Y | 80 | -10.4 | -0.130 ±0.163 | 0.731 | 11.4 | n<100 |
| keltner_d1_trend@v4 | flip | NAS100 | H4 | 5Y | 38 | -8.0 | -0.209 ±0.208 | 0.556 | 10.0 | n<100 |
| keltner_d1_trend@v4 | flip | NAS100 | H4 | 10Y | 75 | -11.5 | -0.153 ±0.159 | 0.672 | 13.6 | n<100 |
| keltner_d1_trend@v4 | flip | GER40 | H4 | 5Y | 32 | -0.7 | -0.021 ±0.254 | 0.949 | 5.4 | n<100 |
| keltner_d1_trend@v4 | flip | GER40 | H4 | 10Y | 69 | -1.5 | -0.022 ±0.168 | 0.947 | 5.4 | n<100 |
| keltner_d1_trend@v4 | flip | US500 | H4 | 5Y | 33 | -5.1 | -0.154 ±0.252 | 0.681 | 8.8 | n<100 |
| keltner_d1_trend@v4 | flip | US500 | H4 | 10Y | 73 | -4.6 | -0.063 ±0.164 | 0.85 | 8.8 | n<100 |
| keltner_d1_trend@v4 | flip | XAGUSD | H4 | 5Y | 32 | -7.9 | -0.248 ±0.238 | 0.517 | 7.9 | n<100 |
| keltner_d1_trend@v4 | flip | XAGUSD | H4 | 10Y | 73 | -15.3 | -0.210 ±0.161 | 0.58 | 15.9 | n<100 |
| keltner_d1_trend@v4 | flip | ETHUSD | H4 | 5Y | 40 | -1.1 | -0.028 ±0.220 | 0.93 | 7.5 | n<100 |
| keltner_d1_trend@v4 | flip | ETHUSD | H4 | 10Y | 82 | -23.8 | -0.290 ±0.169 | 0.5 | 27.2 | n<100 ! |
| keltner_d1_trend@v4 | flip | USDJPY | H4 | 5Y | 46 | -3.2 | -0.069 ±0.207 | 0.834 | 7.7 | n<100 |
| keltner_d1_trend@v4 | flip | USDJPY | H4 | 10Y | 78 | -2.4 | -0.031 ±0.158 | 0.923 | 7.9 | n<100 |
| keltner_d1_trend@v4 | anytime_long | BTCUSD | H4 | 5Y | 146 | +359.1 | +2.460 ±3.533 | 3.619 | 34.8 |  |
| keltner_d1_trend@v4 | anytime_long | BTCUSD | H4 | 10Y | 240 | +399.1 | +1.663 ±2.183 | 2.735 | 36.0 | ! |
| keltner_d1_trend@v4 | anytime_long | XAUUSD | H4 | 5Y | 205 | +68.3 | +0.333 ±0.746 | 1.349 | 56.6 |  |
| keltner_d1_trend@v4 | anytime_long | XAUUSD | H4 | 10Y | 347 | +34.7 | +0.100 ±0.541 | 1.099 | 105.9 |  |
| keltner_d1_trend@v4 | anytime_long | NAS100 | H4 | 5Y | 162 | +66.6 | +0.411 ±0.871 | 1.472 | 55.5 |  |
| keltner_d1_trend@v4 | anytime_long | NAS100 | H4 | 10Y | 325 | -26.4 | -0.081 ±0.451 | 0.912 | 93.3 |  |
| keltner_d1_trend@v4 | anytime_long | GER40 | H4 | 5Y | 169 | +8.4 | +0.050 ±0.623 | 1.054 | 40.3 |  |
| keltner_d1_trend@v4 | anytime_long | GER40 | H4 | 10Y | 384 | -135.5 | -0.353 ±0.293 | 0.622 | 185.5 |  |
| keltner_d1_trend@v4 | anytime_long | US500 | H4 | 5Y | 131 | -33.6 | -0.257 ±0.638 | 0.727 | 49.5 |  |
| keltner_d1_trend@v4 | anytime_long | US500 | H4 | 10Y | 331 | -78.5 | -0.237 ±0.350 | 0.749 | 82.0 |  |
| keltner_d1_trend@v4 | anytime_long | XAGUSD | H4 | 5Y | 154 | +87.7 | +0.570 ±1.743 | 1.55 | 73.3 |  |
| keltner_d1_trend@v4 | anytime_long | XAGUSD | H4 | 10Y | 306 | +36.8 | +0.120 ±0.979 | 1.111 | 140.1 |  |
| keltner_d1_trend@v4 | anytime_long | ETHUSD | H4 | 5Y | 121 | +14.2 | +0.117 ±0.879 | 1.123 | 30.4 |  |
| keltner_d1_trend@v4 | anytime_long | ETHUSD | H4 | 10Y | 229 | +58.7 | +0.256 ±0.785 | 1.24 | 67.3 | ! |
| keltner_d1_trend@v4 | anytime_long | USDJPY | H4 | 5Y | 175 | +743.6 | +4.249 ±6.244 | 5.345 | 60.7 |  |
| keltner_d1_trend@v4 | anytime_long | USDJPY | H4 | 10Y | 245 | +798.9 | +3.261 ±4.499 | 4.232 | 104.4 |  |
| keltner_d1_trend@v4 | anytime_short | BTCUSD | H4 | 5Y | 59 | +96.5 | +1.636 ±3.458 | 2.642 | 36.9 | n<100 |
| keltner_d1_trend@v4 | anytime_short | BTCUSD | H4 | 10Y | 114 | +61.7 | +0.542 ±1.862 | 1.443 | 57.4 | ! |
| keltner_d1_trend@v4 | anytime_short | XAUUSD | H4 | 5Y | 72 | -35.7 | -0.496 ±0.440 | 0.477 | 49.9 | n<100 |
| keltner_d1_trend@v4 | anytime_short | XAUUSD | H4 | 10Y | 137 | -71.3 | -0.520 ±0.336 | 0.468 | 101.4 |  |
| keltner_d1_trend@v4 | anytime_short | NAS100 | H4 | 5Y | 38 | -18.1 | -0.478 ±0.373 | 0.43 | 20.9 | n<100 |
| keltner_d1_trend@v4 | anytime_short | NAS100 | H4 | 10Y | 46 | -25.0 | -0.543 ±0.311 | 0.354 | 25.0 | n<100 |
| keltner_d1_trend@v4 | anytime_short | GER40 | H4 | 5Y | 25 | +26.5 | +1.058 ±2.198 | 2.414 | 7.4 | n<100 |
| keltner_d1_trend@v4 | anytime_short | GER40 | H4 | 10Y | 97 | -2.8 | -0.028 ±0.743 | 0.968 | 53.8 | n<100 |
| keltner_d1_trend@v4 | anytime_short | US500 | H4 | 5Y | 37 | -11.2 | -0.304 ±0.437 | 0.597 | 16.4 | n<100 |
| keltner_d1_trend@v4 | anytime_short | US500 | H4 | 10Y | 50 | -20.9 | -0.418 ±0.333 | 0.463 | 20.9 | n<100 |
| keltner_d1_trend@v4 | anytime_short | XAGUSD | H4 | 5Y | 43 | -14.1 | -0.328 ±0.748 | 0.672 | 20.2 | n<100 |
| keltner_d1_trend@v4 | anytime_short | XAGUSD | H4 | 10Y | 221 | -191.5 | -0.866 ±0.225 | 0.258 | 197.9 |  |
| keltner_d1_trend@v4 | anytime_short | ETHUSD | H4 | 5Y | 67 | -23.0 | -0.343 ±0.569 | 0.62 | 37.3 | n<100 |
| keltner_d1_trend@v4 | anytime_short | ETHUSD | H4 | 10Y | 109 | -70.8 | -0.649 ±0.414 | 0.415 | 70.8 | ! |
| keltner_d1_trend@v4 | anytime_short | USDJPY | H4 | 5Y | 55 | -53.2 | -0.968 ±0.323 | 0.161 | 58.1 | n<100 |
| keltner_d1_trend@v4 | anytime_short | USDJPY | H4 | 10Y | 213 | -208.5 | -0.979 ±0.148 | 0.159 | 208.8 |  |

Data warnings:
- keltner_d1_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|anytime_long|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|anytime_short|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
