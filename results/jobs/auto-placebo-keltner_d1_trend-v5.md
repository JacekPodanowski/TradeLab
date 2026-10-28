# JOB auto-placebo-keltner_d1_trend-v5 | placebo | keltner_d1_trend@v5 | 2026-10-28 01:57 UTC | 48 runs in 381s
Q: Does keltner_d1_trend@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | 5Y | 170 | +58.7 | +0.345 ±0.288 | screen ✓ |
| keltner_d1_trend@v5 | base | 10Y | 299 | +56.7 | +0.190 ±0.186 | screen ✓ |
| keltner_d1_trend@v5 | flip | 5Y | 277 | -37.6 | -0.136 ±0.091 |  |
| keltner_d1_trend@v5 | flip | 10Y | 480 | -101.0 | -0.210 ±0.070 |  |
| keltner_d1_trend@v5 | anytime | 5Y | 1022 | +685.5 | +0.671 ±0.641 | screen ✓ |
| keltner_d1_trend@v5 | anytime | 10Y | 1685 | +581.8 | +0.345 ±0.408 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | 5Y | 168 (2 + 109 unpaired) | +0.359 | -0.192 | +0.088 | +0.271 | 0.009 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v5 | 10Y | 296 (3 + 184 unpaired) | +0.200 | -0.270 | -0.033 | +0.093 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 (timing) | 5Y | 170 | 1022 | +0.399 | +0.064 | +0.051 | +0.271 | 0.004 | beats any moment |
| keltner_d1_trend@v5 (timing) | 10Y | 299 | 1685 | +0.265 | +0.045 | +0.035 | +0.175 | 0.003 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 5Y | 25 | +13.8 | +0.554 ±0.796 | 2.136 | 2.7 | n<100 |
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 10Y | 39 | +21.0 | +0.540 ±0.615 | 2.144 | 4.5 | n<100 ! |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 5Y | 29 | +3.7 | +0.127 ±0.527 | 1.245 | 5.6 | n<100 |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 10Y | 42 | +5.6 | +0.134 ±0.419 | 1.258 | 8.8 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.26 | 4.3 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 10Y | 55 | -3.7 | -0.067 ±0.216 | 0.842 | 7.5 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 5Y | 26 | -4.1 | -0.157 ±0.354 | 0.669 | 6.6 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 10Y | 39 | -7.7 | -0.197 ±0.276 | 0.612 | 10.2 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 5Y | 17 | +4.5 | +0.264 ±0.576 | 1.691 | 3.2 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 10Y | 48 | -1.6 | -0.034 ±0.323 | 0.93 | 9.9 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 5Y | 14 | +23.5 | +1.682 ±2.335 | 6.551 | 2.5 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 10Y | 23 | +18.7 | +0.813 ±1.457 | 2.843 | 7.5 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 5Y | 14 | +0.2 | +0.013 ±0.725 | 1.024 | 4.4 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 10Y | 30 | +9.3 | +0.310 ±0.538 | 1.584 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 5Y | 20 | +14.6 | +0.729 ±0.923 | 3.248 | 2.9 | n<100 |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 10Y | 23 | +15.0 | +0.654 ±0.804 | 3.296 | 2.9 | n<100 |
| keltner_d1_trend@v5 | flip | BTCUSD | H4 | 5Y | 42 | -5.9 | -0.141 ±0.238 | 0.731 | 10.3 | n<100 |
| keltner_d1_trend@v5 | flip | BTCUSD | H4 | 10Y | 64 | -15.8 | -0.247 ±0.191 | 0.573 | 19.2 | n<100 ! |
| keltner_d1_trend@v5 | flip | XAUUSD | H4 | 5Y | 43 | -2.1 | -0.048 ±0.241 | 0.902 | 8.5 | n<100 |
| keltner_d1_trend@v5 | flip | XAUUSD | H4 | 10Y | 64 | -9.8 | -0.153 ±0.197 | 0.721 | 11.9 | n<100 |
| keltner_d1_trend@v5 | flip | NAS100 | H4 | 5Y | 41 | -7.7 | -0.188 ±0.242 | 0.661 | 9.9 | n<100 |
| keltner_d1_trend@v5 | flip | NAS100 | H4 | 10Y | 84 | -17.7 | -0.211 ±0.169 | 0.627 | 20.5 | n<100 |
| keltner_d1_trend@v5 | flip | GER40 | H4 | 5Y | 38 | -2.9 | -0.077 ±0.234 | 0.831 | 6.0 | n<100 |
| keltner_d1_trend@v5 | flip | GER40 | H4 | 10Y | 57 | -1.4 | -0.024 ±0.191 | 0.943 | 6.0 | n<100 |
| keltner_d1_trend@v5 | flip | US500 | H4 | 5Y | 30 | -7.1 | -0.236 ±0.265 | 0.569 | 10.3 | n<100 |
| keltner_d1_trend@v5 | flip | US500 | H4 | 10Y | 82 | -20.0 | -0.244 ±0.162 | 0.559 | 23.2 | n<100 |
| keltner_d1_trend@v5 | flip | XAGUSD | H4 | 5Y | 27 | -6.8 | -0.253 ±0.279 | 0.551 | 7.7 | n<100 |
| keltner_d1_trend@v5 | flip | XAGUSD | H4 | 10Y | 39 | -7.4 | -0.189 ±0.238 | 0.643 | 9.6 | n<100 |
| keltner_d1_trend@v5 | flip | ETHUSD | H4 | 5Y | 22 | +0.7 | +0.031 ±0.325 | 1.073 | 4.8 | n<100 |
| keltner_d1_trend@v5 | flip | ETHUSD | H4 | 10Y | 51 | -21.0 | -0.411 ±0.244 | 0.424 | 26.4 | n<100 ! |
| keltner_d1_trend@v5 | flip | USDJPY | H4 | 5Y | 34 | -5.8 | -0.170 ±0.272 | 0.684 | 8.0 | n<100 |
| keltner_d1_trend@v5 | flip | USDJPY | H4 | 10Y | 39 | -8.0 | -0.205 ±0.251 | 0.632 | 9.4 | n<100 |
| keltner_d1_trend@v5 | anytime | BTCUSD | H4 | 5Y | 139 | +396.3 | +2.851 ±3.723 | 4.088 | 29.8 |  |
| keltner_d1_trend@v5 | anytime | BTCUSD | H4 | 10Y | 200 | +421.9 | +2.109 ±2.615 | 3.28 | 30.1 | ! |
| keltner_d1_trend@v5 | anytime | XAUUSD | H4 | 5Y | 158 | +98.1 | +0.621 ±0.955 | 1.662 | 36.9 |  |
| keltner_d1_trend@v5 | anytime | XAUUSD | H4 | 10Y | 259 | +108.7 | +0.420 ±0.717 | 1.426 | 84.5 |  |
| keltner_d1_trend@v5 | anytime | NAS100 | H4 | 5Y | 139 | +38.4 | +0.276 ±0.857 | 1.321 | 50.0 |  |
| keltner_d1_trend@v5 | anytime | NAS100 | H4 | 10Y | 267 | -37.2 | -0.139 ±0.464 | 0.845 | 75.9 |  |
| keltner_d1_trend@v5 | anytime | GER40 | H4 | 5Y | 224 | -29.6 | -0.132 ±0.481 | 0.858 | 79.4 |  |
| keltner_d1_trend@v5 | anytime | GER40 | H4 | 10Y | 289 | -68.3 | -0.236 ±0.381 | 0.747 | 119.4 |  |
| keltner_d1_trend@v5 | anytime | US500 | H4 | 5Y | 103 | -14.2 | -0.138 ±0.803 | 0.851 | 50.3 |  |
| keltner_d1_trend@v5 | anytime | US500 | H4 | 10Y | 239 | -42.6 | -0.178 ±0.458 | 0.807 | 53.5 |  |
| keltner_d1_trend@v5 | anytime | XAGUSD | H4 | 5Y | 99 | +114.1 | +1.153 ±2.678 | 2.155 | 47.9 | n<100 |
| keltner_d1_trend@v5 | anytime | XAGUSD | H4 | 10Y | 175 | +37.5 | +0.214 ±1.519 | 1.205 | 119.3 |  |
| keltner_d1_trend@v5 | anytime | ETHUSD | H4 | 5Y | 70 | -20.8 | -0.297 ±0.567 | 0.69 | 25.6 | n<100 |
| keltner_d1_trend@v5 | anytime | ETHUSD | H4 | 10Y | 151 | +43.4 | +0.287 ±0.933 | 1.289 | 40.0 | ! |
| keltner_d1_trend@v5 | anytime | USDJPY | H4 | 5Y | 90 | +103.2 | +1.147 ±2.042 | 2.301 | 25.3 | n<100 |
| keltner_d1_trend@v5 | anytime | USDJPY | H4 | 10Y | 105 | +118.5 | +1.128 ±1.781 | 2.282 | 29.3 |  |

Data warnings:
- keltner_d1_trend@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
