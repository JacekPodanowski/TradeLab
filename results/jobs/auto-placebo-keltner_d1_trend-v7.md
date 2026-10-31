# JOB auto-placebo-keltner_d1_trend-v7 | placebo | keltner_d1_trend@v7 | 2026-10-31 08:48 UTC | 48 runs in 98s
Q: Does keltner_d1_trend@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | 5Y | 319 | +161.0 | +0.505 ±0.306 | screen ✓ |
| keltner_d1_trend@v7 | base | 10Y | 602 | +156.0 | +0.259 ±0.196 | screen ✓ |
| keltner_d1_trend@v7 | flip | 5Y | 599 | -94.4 | -0.158 ±0.083 |  |
| keltner_d1_trend@v7 | flip | 10Y | 1123 | -264.5 | -0.235 ±0.059 |  |
| keltner_d1_trend@v7 | anytime | 5Y | 5577 | +42.2 | +0.008 ±0.021 |  |
| keltner_d1_trend@v7 | anytime | 10Y | 10674 | -289.7 | -0.027 ±0.014 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | 5Y | 287 (32 + 312 unpaired) | +0.575 | -0.155 | +0.212 | +0.407 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v7 | 10Y | 550 (52 + 573 unpaired) | +0.298 | -0.246 | +0.025 | +0.148 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 (timing) | 5Y | 319 | 5577 | +0.519 | +0.001 | -0.010 | +0.169 | 0.001 | beats any moment |
| keltner_d1_trend@v7 (timing) | 10Y | 602 | 10674 | +0.347 | -0.016 | -0.025 | +0.117 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 5Y | 43 | +37.5 | +0.872 ±1.014 | 2.261 | 8.0 | n<100 |
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 10Y | 70 | +69.4 | +0.991 ±0.794 | 2.447 | 8.1 | n<100 ! |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 5Y | 44 | +21.3 | +0.483 ±0.790 | 1.688 | 7.0 | n<100 |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 10Y | 78 | +27.7 | +0.355 ±0.533 | 1.513 | 10.2 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 5Y | 38 | +9.1 | +0.240 ±0.561 | 1.418 | 5.7 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 10Y | 82 | -6.1 | -0.075 ±0.315 | 0.888 | 19.3 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 5Y | 33 | +5.4 | +0.164 ±0.601 | 1.266 | 6.4 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 10Y | 72 | -7.9 | -0.110 ±0.333 | 0.839 | 19.8 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 5Y | 35 | +6.3 | +0.181 ±0.529 | 1.317 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 10Y | 79 | -12.6 | -0.160 ±0.332 | 0.772 | 24.8 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 5Y | 39 | +26.7 | +0.684 ±1.367 | 1.978 | 14.7 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 10Y | 78 | +22.7 | +0.291 ±0.758 | 1.385 | 26.2 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 5Y | 44 | +30.3 | +0.688 ±0.719 | 2.055 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 10Y | 73 | +30.9 | +0.424 ±0.533 | 1.541 | 16.1 | n<100 ! |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 5Y | 43 | +24.5 | +0.570 ±0.916 | 1.974 | 5.2 | n<100 |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 10Y | 70 | +32.0 | +0.458 ±0.652 | 1.795 | 11.1 | n<100 |
| keltner_d1_trend@v7 | flip | BTCUSD | H4 | 5Y | 87 | -14.7 | -0.169 ±0.219 | 0.753 | 21.8 | n<100 |
| keltner_d1_trend@v7 | flip | BTCUSD | H4 | 10Y | 138 | -43.7 | -0.317 ±0.169 | 0.58 | 47.2 | ! |
| keltner_d1_trend@v7 | flip | XAUUSD | H4 | 5Y | 75 | -1.3 | -0.017 ±0.243 | 0.973 | 10.5 | n<100 |
| keltner_d1_trend@v7 | flip | XAUUSD | H4 | 10Y | 143 | -16.9 | -0.118 ±0.172 | 0.82 | 29.8 |  |
| keltner_d1_trend@v7 | flip | NAS100 | H4 | 5Y | 75 | -18.9 | -0.252 ±0.229 | 0.642 | 23.6 | n<100 |
| keltner_d1_trend@v7 | flip | NAS100 | H4 | 10Y | 163 | -46.3 | -0.284 ±0.153 | 0.604 | 52.7 |  |
| keltner_d1_trend@v7 | flip | GER40 | H4 | 5Y | 56 | -6.7 | -0.119 ±0.261 | 0.812 | 9.0 | n<100 |
| keltner_d1_trend@v7 | flip | GER40 | H4 | 10Y | 118 | -12.1 | -0.103 ±0.183 | 0.838 | 13.4 |  |
| keltner_d1_trend@v7 | flip | US500 | H4 | 5Y | 73 | -11.6 | -0.158 ±0.247 | 0.765 | 15.7 | n<100 |
| keltner_d1_trend@v7 | flip | US500 | H4 | 10Y | 160 | -39.8 | -0.249 ±0.155 | 0.644 | 42.7 |  |
| keltner_d1_trend@v7 | flip | XAGUSD | H4 | 5Y | 70 | -13.4 | -0.192 ±0.234 | 0.718 | 14.3 | n<100 |
| keltner_d1_trend@v7 | flip | XAGUSD | H4 | 10Y | 137 | -43.6 | -0.318 ±0.165 | 0.574 | 45.1 |  |
| keltner_d1_trend@v7 | flip | ETHUSD | H4 | 5Y | 80 | -20.2 | -0.252 ±0.222 | 0.649 | 26.4 | n<100 |
| keltner_d1_trend@v7 | flip | ETHUSD | H4 | 10Y | 131 | -52.6 | -0.402 ±0.165 | 0.49 | 60.6 | ! |
| keltner_d1_trend@v7 | flip | USDJPY | H4 | 5Y | 83 | -7.7 | -0.092 ±0.237 | 0.863 | 20.6 | n<100 |
| keltner_d1_trend@v7 | flip | USDJPY | H4 | 10Y | 133 | -9.5 | -0.072 ±0.184 | 0.89 | 21.2 |  |
| keltner_d1_trend@v7 | anytime | BTCUSD | H4 | 5Y | 812 | +5.7 | +0.007 ±0.066 | 1.044 | 23.7 |  |
| keltner_d1_trend@v7 | anytime | BTCUSD | H4 | 10Y | 1347 | -29.6 | -0.022 ±0.050 | 0.879 | 68.5 | ! |
| keltner_d1_trend@v7 | anytime | XAUUSD | H4 | 5Y | 664 | +41.7 | +0.063 ±0.066 | 1.558 | 9.9 |  |
| keltner_d1_trend@v7 | anytime | XAUUSD | H4 | 10Y | 1425 | +20.0 | +0.014 ±0.037 | 1.113 | 27.3 |  |
| keltner_d1_trend@v7 | anytime | NAS100 | H4 | 5Y | 616 | +1.6 | +0.003 ±0.045 | 1.019 | 14.5 |  |
| keltner_d1_trend@v7 | anytime | NAS100 | H4 | 10Y | 1115 | -20.7 | -0.019 ±0.032 | 0.877 | 31.3 |  |
| keltner_d1_trend@v7 | anytime | GER40 | H4 | 5Y | 673 | -22.1 | -0.033 ±0.043 | 0.783 | 27.4 |  |
| keltner_d1_trend@v7 | anytime | GER40 | H4 | 10Y | 1320 | -44.6 | -0.034 ±0.028 | 0.772 | 50.9 |  |
| keltner_d1_trend@v7 | anytime | US500 | H4 | 5Y | 605 | -17.9 | -0.030 ±0.043 | 0.8 | 21.9 |  |
| keltner_d1_trend@v7 | anytime | US500 | H4 | 10Y | 1106 | -49.1 | -0.044 ±0.032 | 0.734 | 50.8 |  |
| keltner_d1_trend@v7 | anytime | XAGUSD | H4 | 5Y | 729 | -4.8 | -0.007 ±0.078 | 0.958 | 44.4 |  |
| keltner_d1_trend@v7 | anytime | XAGUSD | H4 | 10Y | 1520 | -99.8 | -0.066 ±0.043 | 0.627 | 146.0 |  |
| keltner_d1_trend@v7 | anytime | ETHUSD | H4 | 5Y | 840 | +16.4 | +0.019 ±0.050 | 1.135 | 15.1 |  |
| keltner_d1_trend@v7 | anytime | ETHUSD | H4 | 10Y | 1376 | -67.9 | -0.049 ±0.036 | 0.735 | 98.3 | ! |
| keltner_d1_trend@v7 | anytime | USDJPY | H4 | 5Y | 638 | +21.7 | +0.034 ±0.074 | 1.224 | 13.3 |  |
| keltner_d1_trend@v7 | anytime | USDJPY | H4 | 10Y | 1465 | +2.0 | +0.001 ±0.037 | 1.01 | 36.8 |  |

Data warnings:
- keltner_d1_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
