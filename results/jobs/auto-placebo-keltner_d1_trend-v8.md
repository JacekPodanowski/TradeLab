# JOB auto-placebo-keltner_d1_trend-v8 | placebo | keltner_d1_trend@v8 | 2026-11-02 09:12 UTC | 48 runs in 105s
Q: Does keltner_d1_trend@v8's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | 5Y | 338 | +216.6 | +0.641 ±0.357 | screen ✓ |
| keltner_d1_trend@v8 | base | 10Y | 651 | +214.2 | +0.329 ±0.223 | screen ✓ |
| keltner_d1_trend@v8 | flip | 5Y | 636 | -99.7 | -0.157 ±0.090 |  |
| keltner_d1_trend@v8 | flip | 10Y | 1229 | -300.3 | -0.244 ±0.064 |  |
| keltner_d1_trend@v8 | anytime | 5Y | 5616 | +55.4 | +0.010 ±0.026 |  |
| keltner_d1_trend@v8 | anytime | 10Y | 10722 | -343.3 | -0.032 ±0.017 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | 5Y | 298 (40 + 338 unpaired) | +0.713 | -0.120 | +0.296 | +0.518 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v8 | 10Y | 582 (69 + 647 unpaired) | +0.400 | -0.249 | +0.076 | +0.221 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 (timing) | 5Y | 338 | 5616 | +0.656 | -0.004 | -0.016 | +0.234 | 0.001 | beats any moment |
| keltner_d1_trend@v8 (timing) | 10Y | 651 | 10722 | +0.447 | -0.021 | -0.029 | +0.112 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 5Y | 45 | +53.2 | +1.181 ±1.187 | 2.715 | 9.1 | n<100 |
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 10Y | 74 | +92.4 | +1.249 ±0.920 | 2.748 | 9.1 | n<100 ! |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 5Y | 44 | +33.1 | +0.752 ±0.967 | 2.035 | 8.6 | n<100 |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 10Y | 81 | +41.5 | +0.512 ±0.630 | 1.691 | 11.7 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 5Y | 40 | +18.4 | +0.461 ±0.686 | 1.738 | 6.0 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 10Y | 90 | -3.9 | -0.043 ±0.355 | 0.941 | 25.9 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 5Y | 37 | +5.5 | +0.148 ±0.668 | 1.204 | 7.3 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 10Y | 80 | -10.5 | -0.132 ±0.367 | 0.831 | 25.3 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 5Y | 35 | +14.1 | +0.404 ±0.662 | 1.668 | 7.2 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 10Y | 82 | -4.3 | -0.053 ±0.394 | 0.929 | 26.4 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 5Y | 44 | +30.8 | +0.700 ±1.504 | 1.874 | 20.9 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 10Y | 85 | +26.5 | +0.311 ±0.857 | 1.372 | 30.9 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 5Y | 48 | +28.5 | +0.594 ±0.803 | 1.78 | 8.4 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 10Y | 82 | +35.1 | +0.428 ±0.579 | 1.496 | 18.7 | n<100 ! |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 5Y | 45 | +32.9 | +0.732 ±1.083 | 2.168 | 7.5 | n<100 |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 10Y | 77 | +37.6 | +0.488 ±0.737 | 1.731 | 17.0 | n<100 |
| keltner_d1_trend@v8 | flip | BTCUSD | H4 | 5Y | 94 | -26.3 | -0.280 ±0.220 | 0.634 | 33.0 | n<100 |
| keltner_d1_trend@v8 | flip | BTCUSD | H4 | 10Y | 151 | -54.8 | -0.363 ±0.173 | 0.551 | 59.4 | ! |
| keltner_d1_trend@v8 | flip | XAUUSD | H4 | 5Y | 81 | -0.1 | -0.001 ±0.267 | 0.998 | 11.7 | n<100 |
| keltner_d1_trend@v8 | flip | XAUUSD | H4 | 10Y | 154 | -20.6 | -0.134 ±0.186 | 0.813 | 33.9 |  |
| keltner_d1_trend@v8 | flip | NAS100 | H4 | 5Y | 77 | -14.4 | -0.187 ±0.256 | 0.741 | 19.2 | n<100 |
| keltner_d1_trend@v8 | flip | NAS100 | H4 | 10Y | 175 | -43.4 | -0.248 ±0.168 | 0.669 | 48.5 |  |
| keltner_d1_trend@v8 | flip | GER40 | H4 | 5Y | 61 | -4.6 | -0.076 ±0.280 | 0.886 | 10.8 | n<100 |
| keltner_d1_trend@v8 | flip | GER40 | H4 | 10Y | 131 | -10.4 | -0.080 ±0.196 | 0.883 | 14.2 |  |
| keltner_d1_trend@v8 | flip | US500 | H4 | 5Y | 79 | -14.8 | -0.188 ±0.265 | 0.744 | 18.8 | n<100 |
| keltner_d1_trend@v8 | flip | US500 | H4 | 10Y | 179 | -52.6 | -0.294 ±0.167 | 0.623 | 54.6 |  |
| keltner_d1_trend@v8 | flip | XAGUSD | H4 | 5Y | 76 | -16.3 | -0.214 ±0.246 | 0.708 | 16.3 | n<100 |
| keltner_d1_trend@v8 | flip | XAGUSD | H4 | 10Y | 157 | -57.0 | -0.363 ±0.168 | 0.552 | 58.6 |  |
| keltner_d1_trend@v8 | flip | ETHUSD | H4 | 5Y | 82 | -16.5 | -0.201 ±0.253 | 0.734 | 24.9 | n<100 |
| keltner_d1_trend@v8 | flip | ETHUSD | H4 | 10Y | 142 | -54.7 | -0.385 ±0.178 | 0.535 | 65.3 | ! |
| keltner_d1_trend@v8 | flip | USDJPY | H4 | 5Y | 86 | -6.6 | -0.077 ±0.264 | 0.895 | 22.4 | n<100 |
| keltner_d1_trend@v8 | flip | USDJPY | H4 | 10Y | 140 | -6.8 | -0.048 ±0.205 | 0.932 | 23.5 |  |
| keltner_d1_trend@v8 | anytime | BTCUSD | H4 | 5Y | 804 | +14.1 | +0.018 ±0.082 | 1.091 | 27.9 |  |
| keltner_d1_trend@v8 | anytime | BTCUSD | H4 | 10Y | 1355 | -30.4 | -0.022 ±0.061 | 0.898 | 82.3 | ! |
| keltner_d1_trend@v8 | anytime | XAUUSD | H4 | 5Y | 676 | +49.9 | +0.074 ±0.081 | 1.521 | 12.1 |  |
| keltner_d1_trend@v8 | anytime | XAUUSD | H4 | 10Y | 1432 | +22.5 | +0.016 ±0.046 | 1.101 | 33.9 |  |
| keltner_d1_trend@v8 | anytime | NAS100 | H4 | 5Y | 623 | +5.8 | +0.009 ±0.058 | 1.057 | 17.3 |  |
| keltner_d1_trend@v8 | anytime | NAS100 | H4 | 10Y | 1115 | -12.4 | -0.011 ±0.041 | 0.939 | 31.7 |  |
| keltner_d1_trend@v8 | anytime | GER40 | H4 | 5Y | 679 | -29.6 | -0.044 ±0.053 | 0.769 | 33.4 |  |
| keltner_d1_trend@v8 | anytime | GER40 | H4 | 10Y | 1319 | -55.1 | -0.042 ±0.035 | 0.772 | 58.9 |  |
| keltner_d1_trend@v8 | anytime | US500 | H4 | 5Y | 613 | -24.8 | -0.040 ±0.053 | 0.785 | 29.1 |  |
| keltner_d1_trend@v8 | anytime | US500 | H4 | 10Y | 1110 | -53.5 | -0.048 ±0.040 | 0.762 | 57.9 |  |
| keltner_d1_trend@v8 | anytime | XAGUSD | H4 | 5Y | 743 | -9.8 | -0.013 ±0.096 | 0.932 | 55.8 |  |
| keltner_d1_trend@v8 | anytime | XAGUSD | H4 | 10Y | 1540 | -132.9 | -0.086 ±0.052 | 0.605 | 178.9 |  |
| keltner_d1_trend@v8 | anytime | ETHUSD | H4 | 5Y | 844 | +19.1 | +0.023 ±0.060 | 1.129 | 19.6 |  |
| keltner_d1_trend@v8 | anytime | ETHUSD | H4 | 10Y | 1390 | -85.9 | -0.062 ±0.044 | 0.731 | 124.7 | ! |
| keltner_d1_trend@v8 | anytime | USDJPY | H4 | 5Y | 634 | +30.5 | +0.048 ±0.092 | 1.262 | 16.1 |  |
| keltner_d1_trend@v8 | anytime | USDJPY | H4 | 10Y | 1461 | +4.5 | +0.003 ±0.046 | 1.018 | 46.3 |  |

Data warnings:
- keltner_d1_trend@v8|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|flip|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|flip|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|anytime|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|anytime|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
