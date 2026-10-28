# JOB auto-placebo-keltner_d1_trend-v6 | placebo | keltner_d1_trend@v6 | 2026-10-28 10:25 UTC | 48 runs in 201s
Q: Does keltner_d1_trend@v6's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | 5Y | 203 | +24.7 | +0.121 ±0.149 | screen ✓ |
| keltner_d1_trend@v6 | base | 10Y | 375 | +36.9 | +0.098 ±0.134 | screen ✓ |
| keltner_d1_trend@v6 | flip | 5Y | 289 | -53.7 | -0.186 ±0.085 |  |
| keltner_d1_trend@v6 | flip | 10Y | 537 | -122.9 | -0.229 ±0.066 |  |
| keltner_d1_trend@v6 | anytime | 5Y | 1571 | +23.7 | +0.015 ±0.275 |  |
| keltner_d1_trend@v6 | anytime | 10Y | 2784 | -340.6 | -0.122 ±0.216 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | 5Y | 178 (25 + 111 unpaired) | +0.165 | -0.184 | -0.007 | +0.120 | 0.014 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v6 | 10Y | 332 (43 + 205 unpaired) | +0.084 | -0.205 | -0.060 | +0.038 | 0.009 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 (timing) | 5Y | 203 | 1571 | +0.142 | +0.010 | +0.015 | +0.098 | 0.007 | beats any moment |
| keltner_d1_trend@v6 (timing) | 10Y | 375 | 2784 | +0.087 | +0.000 | +0.001 | +0.067 | 0.017 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 5Y | 28 | -0.2 | -0.006 ±0.462 | 0.988 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 10Y | 45 | +18.4 | +0.409 ±0.655 | 1.727 | 5.7 | n<100 ! |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 5Y | 27 | +3.5 | +0.130 ±0.389 | 1.28 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 10Y | 48 | +4.1 | +0.085 ±0.291 | 1.174 | 7.6 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 5Y | 27 | +0.2 | +0.008 ±0.316 | 1.018 | 4.2 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 10Y | 55 | -5.3 | -0.097 ±0.200 | 0.78 | 8.9 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 5Y | 24 | -1.5 | -0.063 ±0.352 | 0.867 | 5.1 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 10Y | 47 | -5.3 | -0.112 ±0.217 | 0.75 | 9.6 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 5Y | 25 | -0.8 | -0.030 ±0.299 | 0.925 | 4.3 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 10Y | 52 | -6.0 | -0.115 ±0.187 | 0.72 | 9.4 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 5Y | 21 | +7.6 | +0.362 ±0.661 | 1.831 | 5.3 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 10Y | 41 | +10.4 | +0.253 ±0.441 | 1.547 | 7.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 5Y | 27 | +4.2 | +0.154 ±0.456 | 1.315 | 3.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 10Y | 40 | +13.8 | +0.344 ±0.618 | 1.613 | 8.1 | n<100 ! |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 5Y | 24 | +11.6 | +0.483 ±0.421 | 3.07 | 1.5 | n<100 |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 10Y | 47 | +6.8 | +0.145 ±0.314 | 1.362 | 8.7 | n<100 |
| keltner_d1_trend@v6 | flip | BTCUSD | H4 | 5Y | 42 | -3.8 | -0.090 ±0.228 | 0.807 | 10.7 | n<100 |
| keltner_d1_trend@v6 | flip | BTCUSD | H4 | 10Y | 71 | -24.3 | -0.342 ±0.189 | 0.454 | 27.8 | n<100 ! |
| keltner_d1_trend@v6 | flip | XAUUSD | H4 | 5Y | 41 | -6.0 | -0.147 ±0.247 | 0.731 | 10.6 | n<100 |
| keltner_d1_trend@v6 | flip | XAUUSD | H4 | 10Y | 74 | -12.6 | -0.171 ±0.182 | 0.688 | 16.9 | n<100 |
| keltner_d1_trend@v6 | flip | NAS100 | H4 | 5Y | 37 | -11.0 | -0.297 ±0.239 | 0.495 | 12.9 | n<100 |
| keltner_d1_trend@v6 | flip | NAS100 | H4 | 10Y | 76 | -23.5 | -0.309 ±0.172 | 0.491 | 26.2 | n<100 |
| keltner_d1_trend@v6 | flip | GER40 | H4 | 5Y | 31 | -2.5 | -0.081 ±0.257 | 0.819 | 7.5 | n<100 |
| keltner_d1_trend@v6 | flip | GER40 | H4 | 10Y | 58 | -5.5 | -0.095 ±0.189 | 0.795 | 8.4 | n<100 |
| keltner_d1_trend@v6 | flip | US500 | H4 | 5Y | 32 | -7.7 | -0.239 ±0.233 | 0.526 | 9.3 | n<100 |
| keltner_d1_trend@v6 | flip | US500 | H4 | 10Y | 67 | -16.8 | -0.251 ±0.171 | 0.531 | 18.9 | n<100 |
| keltner_d1_trend@v6 | flip | XAGUSD | H4 | 5Y | 33 | -6.0 | -0.181 ±0.255 | 0.653 | 9.4 | n<100 |
| keltner_d1_trend@v6 | flip | XAGUSD | H4 | 10Y | 65 | -9.6 | -0.147 ±0.188 | 0.718 | 11.9 | n<100 |
| keltner_d1_trend@v6 | flip | ETHUSD | H4 | 5Y | 39 | -6.3 | -0.161 ±0.227 | 0.667 | 9.6 | n<100 |
| keltner_d1_trend@v6 | flip | ETHUSD | H4 | 10Y | 64 | -27.1 | -0.424 ±0.204 | 0.396 | 30.4 | n<100 ! |
| keltner_d1_trend@v6 | flip | USDJPY | H4 | 5Y | 34 | -10.5 | -0.309 ±0.247 | 0.459 | 12.2 | n<100 |
| keltner_d1_trend@v6 | flip | USDJPY | H4 | 10Y | 62 | -3.5 | -0.056 ±0.187 | 0.872 | 13.4 | n<100 |
| keltner_d1_trend@v6 | anytime | BTCUSD | H4 | 5Y | 234 | -91.1 | -0.389 ±0.399 | 0.615 | 98.5 |  |
| keltner_d1_trend@v6 | anytime | BTCUSD | H4 | 10Y | 342 | -207.5 | -0.607 ±0.444 | 0.533 | 228.1 | ! |
| keltner_d1_trend@v6 | anytime | XAUUSD | H4 | 5Y | 140 | +209.2 | +1.495 ±1.947 | 2.433 | 71.9 |  |
| keltner_d1_trend@v6 | anytime | XAUUSD | H4 | 10Y | 299 | +322.6 | +1.079 ±1.461 | 1.921 | 175.4 |  |
| keltner_d1_trend@v6 | anytime | NAS100 | H4 | 5Y | 196 | +67.8 | +0.346 ±1.100 | 1.372 | 53.5 |  |
| keltner_d1_trend@v6 | anytime | NAS100 | H4 | 10Y | 333 | +64.4 | +0.193 ±0.679 | 1.205 | 57.2 |  |
| keltner_d1_trend@v6 | anytime | GER40 | H4 | 5Y | 198 | -61.3 | -0.310 ±0.399 | 0.678 | 74.5 |  |
| keltner_d1_trend@v6 | anytime | GER40 | H4 | 10Y | 360 | -63.9 | -0.178 ±0.327 | 0.82 | 101.4 |  |
| keltner_d1_trend@v6 | anytime | US500 | H4 | 5Y | 185 | -54.3 | -0.293 ±0.383 | 0.683 | 76.5 |  |
| keltner_d1_trend@v6 | anytime | US500 | H4 | 10Y | 300 | -80.0 | -0.267 ±0.301 | 0.718 | 101.3 |  |
| keltner_d1_trend@v6 | anytime | XAGUSD | H4 | 5Y | 197 | -5.0 | -0.025 ±0.729 | 0.976 | 138.5 |  |
| keltner_d1_trend@v6 | anytime | XAGUSD | H4 | 10Y | 374 | -81.2 | -0.217 ±0.500 | 0.814 | 264.2 |  |
| keltner_d1_trend@v6 | anytime | ETHUSD | H4 | 5Y | 255 | -84.8 | -0.333 ±0.488 | 0.683 | 120.4 |  |
| keltner_d1_trend@v6 | anytime | ETHUSD | H4 | 10Y | 375 | -194.2 | -0.518 ±0.427 | 0.59 | 253.6 | ! |
| keltner_d1_trend@v6 | anytime | USDJPY | H4 | 5Y | 166 | +43.1 | +0.260 ±0.610 | 1.274 | 47.8 |  |
| keltner_d1_trend@v6 | anytime | USDJPY | H4 | 10Y | 401 | -100.8 | -0.251 ±0.297 | 0.749 | 156.2 |  |

Data warnings:
- keltner_d1_trend@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
