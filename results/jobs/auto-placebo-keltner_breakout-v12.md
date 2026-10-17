# JOB auto-placebo-keltner_breakout-v12 | placebo | keltner_breakout@v12 | 2026-10-17 12:57 UTC | 60 runs in 504s
Q: Does keltner_breakout@v12's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | 5Y | 877 | +186.3 | +0.212 ±0.099 | screen ✓ |
| keltner_breakout@v12 | base | 10Y | 1620 | +252.5 | +0.156 ±0.069 | screen ✓ |
| keltner_breakout@v12 | flip | 5Y | 1182 | -197.5 | -0.167 ±0.057 |  |
| keltner_breakout@v12 | flip | 10Y | 2180 | -391.4 | -0.180 ±0.042 |  |
| keltner_breakout@v12 | anytime | 5Y | 7115 | +67.2 | +0.009 ±0.027 |  |
| keltner_breakout@v12 | anytime | 10Y | 13761 | -337.8 | -0.025 ±0.018 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | 5Y | 861 (16 + 321 unpaired) | +0.196 | -0.188 | +0.002 | +0.074 | 0.001 | beats the placebo |
| keltner_breakout@v12 | 10Y | 1597 (23 + 583 unpaired) | +0.149 | -0.196 | -0.025 | +0.027 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 (timing) | 5Y | 877 | 7115 | +0.212 | +0.009 | +0.008 | +0.080 | 0.001 | beats any moment |
| keltner_breakout@v12 (timing) | 10Y | 1620 | 13761 | +0.156 | -0.025 | -0.026 | +0.027 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | BTCUSD | H1 | 5Y | 100 | +36.0 | +0.360 ±0.411 | 1.669 | 9.7 |  |
| keltner_breakout@v12 | base | BTCUSD | H1 | 10Y | 174 | +63.3 | +0.364 ±0.293 | 1.686 | 11.1 | ! |
| keltner_breakout@v12 | base | BTCUSD | H4 | 5Y | 36 | +41.4 | +1.151 ±0.708 | 3.691 | 3.6 | n<100 |
| keltner_breakout@v12 | base | BTCUSD | H4 | 10Y | 80 | +60.8 | +0.759 ±0.426 | 2.605 | 4.5 | n<100 ! |
| keltner_breakout@v12 | base | XAUUSD | H1 | 5Y | 177 | +17.6 | +0.099 ±0.179 | 1.197 | 26.1 |  |
| keltner_breakout@v12 | base | XAUUSD | H1 | 10Y | 261 | +30.6 | +0.117 ±0.160 | 1.225 | 26.1 |  |
| keltner_breakout@v12 | base | XAUUSD | H4 | 5Y | 85 | +4.9 | +0.058 ±0.216 | 1.142 | 10.3 | n<100 |
| keltner_breakout@v12 | base | XAUUSD | H4 | 10Y | 118 | +17.5 | +0.148 ±0.219 | 1.345 | 10.3 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 5Y | 178 | +24.8 | +0.139 ±0.216 | 1.259 | 13.8 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 10Y | 358 | +38.6 | +0.108 ±0.140 | 1.207 | 16.3 |  |
| keltner_breakout@v12 | base | NAS100 | H4 | 5Y | 71 | +11.5 | +0.162 ±0.240 | 1.407 | 7.8 | n<100 |
| keltner_breakout@v12 | base | NAS100 | H4 | 10Y | 135 | +15.9 | +0.118 ±0.168 | 1.286 | 7.8 |  |
| keltner_breakout@v12 | base | XTIUSD | H1 | 5Y | 50 | +7.8 | +0.155 ±0.331 | 1.368 | 6.8 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H1 | 10Y | 131 | -13.4 | -0.102 ±0.183 | 0.807 | 25.3 | ! |
| keltner_breakout@v12 | base | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v12 | base | GER40 | H1 | 5Y | 114 | +23.9 | +0.210 ±0.289 | 1.415 | 12.3 |  |
| keltner_breakout@v12 | base | GER40 | H1 | 10Y | 227 | +28.0 | +0.123 ±0.189 | 1.229 | 18.5 |  |
| keltner_breakout@v12 | base | GER40 | H4 | 5Y | 48 | +9.1 | +0.189 ±0.368 | 1.376 | 6.0 | n<100 |
| keltner_breakout@v12 | base | GER40 | H4 | 10Y | 85 | +13.7 | +0.162 ±0.259 | 1.336 | 10.3 | n<100 |
| keltner_breakout@v12 | flip | BTCUSD | H1 | 5Y | 136 | -5.5 | -0.040 ±0.172 | 0.93 | 17.5 |  |
| keltner_breakout@v12 | flip | BTCUSD | H1 | 10Y | 247 | -59.2 | -0.240 ±0.119 | 0.636 | 63.6 | ! |
| keltner_breakout@v12 | flip | BTCUSD | H4 | 5Y | 51 | -15.8 | -0.309 ±0.253 | 0.542 | 18.3 | n<100 |
| keltner_breakout@v12 | flip | BTCUSD | H4 | 10Y | 107 | -36.0 | -0.336 ±0.171 | 0.493 | 37.6 | ! |
| keltner_breakout@v12 | flip | XAUUSD | H1 | 5Y | 250 | -37.7 | -0.151 ±0.126 | 0.762 | 47.0 |  |
| keltner_breakout@v12 | flip | XAUUSD | H1 | 10Y | 373 | -67.9 | -0.182 ±0.103 | 0.717 | 69.1 |  |
| keltner_breakout@v12 | flip | XAUUSD | H4 | 5Y | 102 | -22.4 | -0.219 ±0.177 | 0.627 | 22.4 |  |
| keltner_breakout@v12 | flip | XAUUSD | H4 | 10Y | 150 | -28.6 | -0.191 ±0.151 | 0.681 | 28.6 |  |
| keltner_breakout@v12 | flip | NAS100 | H1 | 5Y | 252 | -41.9 | -0.166 ±0.128 | 0.733 | 49.3 |  |
| keltner_breakout@v12 | flip | NAS100 | H1 | 10Y | 495 | -89.9 | -0.182 ±0.091 | 0.717 | 96.1 |  |
| keltner_breakout@v12 | flip | NAS100 | H4 | 5Y | 80 | -6.3 | -0.079 ±0.240 | 0.857 | 19.3 | n<100 |
| keltner_breakout@v12 | flip | NAS100 | H4 | 10Y | 167 | -37.6 | -0.225 ±0.143 | 0.618 | 48.4 |  |
| keltner_breakout@v12 | flip | XTIUSD | H1 | 5Y | 67 | -11.1 | -0.165 ±0.250 | 0.747 | 15.1 | n<100 |
| keltner_breakout@v12 | flip | XTIUSD | H1 | 10Y | 172 | -21.8 | -0.127 ±0.146 | 0.789 | 32.0 | ! |
| keltner_breakout@v12 | flip | XTIUSD | H4 | 5Y | 26 | -7.7 | -0.296 ±0.317 | 0.5 | 11.1 | n<100 |
| keltner_breakout@v12 | flip | XTIUSD | H4 | 10Y | 66 | -10.4 | -0.157 ±0.208 | 0.713 | 14.0 | n<100 ! |
| keltner_breakout@v12 | flip | GER40 | H1 | 5Y | 155 | -40.8 | -0.263 ±0.152 | 0.599 | 45.0 |  |
| keltner_breakout@v12 | flip | GER40 | H1 | 10Y | 298 | -29.3 | -0.098 ±0.120 | 0.838 | 46.4 |  |
| keltner_breakout@v12 | flip | GER40 | H4 | 5Y | 63 | -8.3 | -0.132 ±0.203 | 0.73 | 12.5 | n<100 |
| keltner_breakout@v12 | flip | GER40 | H4 | 10Y | 105 | -10.7 | -0.102 ±0.169 | 0.8 | 14.8 |  |
| keltner_breakout@v12 | anytime | BTCUSD | H1 | 5Y | 744 | +13.4 | +0.018 ±0.086 | 1.044 | 35.4 |  |
| keltner_breakout@v12 | anytime | BTCUSD | H1 | 10Y | 1442 | -49.0 | -0.034 ±0.061 | 0.923 | 97.0 | ! |
| keltner_breakout@v12 | anytime | BTCUSD | H4 | 5Y | 412 | +20.7 | +0.050 ±0.123 | 1.128 | 22.5 |  |
| keltner_breakout@v12 | anytime | BTCUSD | H4 | 10Y | 782 | -6.6 | -0.008 ±0.082 | 0.981 | 57.3 | ! |
| keltner_breakout@v12 | anytime | XAUUSD | H1 | 5Y | 1323 | +37.7 | +0.029 ±0.064 | 1.066 | 62.3 |  |
| keltner_breakout@v12 | anytime | XAUUSD | H1 | 10Y | 2031 | +60.8 | +0.030 ±0.052 | 1.07 | 62.3 |  |
| keltner_breakout@v12 | anytime | XAUUSD | H4 | 5Y | 692 | +27.9 | +0.040 ±0.077 | 1.105 | 44.8 |  |
| keltner_breakout@v12 | anytime | XAUUSD | H4 | 10Y | 1072 | +7.5 | +0.007 ±0.062 | 1.018 | 56.0 |  |
| keltner_breakout@v12 | anytime | NAS100 | H1 | 5Y | 1277 | +5.7 | +0.004 ±0.063 | 1.01 | 33.7 |  |
| keltner_breakout@v12 | anytime | NAS100 | H1 | 10Y | 2576 | -95.1 | -0.037 ±0.043 | 0.919 | 119.7 |  |
| keltner_breakout@v12 | anytime | NAS100 | H4 | 5Y | 625 | +33.3 | +0.053 ±0.081 | 1.131 | 22.5 |  |
| keltner_breakout@v12 | anytime | NAS100 | H4 | 10Y | 1272 | +28.2 | +0.022 ±0.056 | 1.053 | 26.4 |  |
| keltner_breakout@v12 | anytime | XTIUSD | H1 | 5Y | 411 | -24.3 | -0.059 ±0.106 | 0.875 | 49.9 |  |
| keltner_breakout@v12 | anytime | XTIUSD | H1 | 10Y | 996 | -69.2 | -0.069 ±0.066 | 0.851 | 87.4 | ! |
| keltner_breakout@v12 | anytime | XTIUSD | H4 | 5Y | 217 | -6.5 | -0.030 ±0.113 | 0.925 | 15.6 |  |
| keltner_breakout@v12 | anytime | XTIUSD | H4 | 10Y | 524 | -2.6 | -0.005 ±0.075 | 0.987 | 15.6 | ! |
| keltner_breakout@v12 | anytime | GER40 | H1 | 5Y | 904 | -33.9 | -0.038 ±0.082 | 0.921 | 46.3 |  |
| keltner_breakout@v12 | anytime | GER40 | H1 | 10Y | 1962 | -159.8 | -0.081 ±0.051 | 0.828 | 184.5 |  |
| keltner_breakout@v12 | anytime | GER40 | H4 | 5Y | 510 | -6.8 | -0.013 ±0.088 | 0.968 | 26.7 |  |
| keltner_breakout@v12 | anytime | GER40 | H4 | 10Y | 1104 | -52.0 | -0.047 ±0.055 | 0.883 | 75.4 |  |

Data warnings:
- keltner_breakout@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
