# JOB auto-placebo-keltner_breakout-v5 | placebo | keltner_breakout@v5 | 2026-10-14 01:13 UTC | 60 runs in 162s
Q: Does keltner_breakout@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v5 | base | 5Y | 3093 | +272.9 | +0.088 ±0.061 | screen ✓ |
| keltner_breakout@v5 | base | 10Y | 5674 | +372.5 | +0.066 ±0.045 | screen ✓ |
| keltner_breakout@v5 | flip | 5Y | 3972 | -504.5 | -0.127 ±0.038 |  |
| keltner_breakout@v5 | flip | 10Y | 7433 | -1235.0 | -0.166 ±0.027 |  |
| keltner_breakout@v5 | anytime | 5Y | 19146 | -451.7 | -0.024 ±0.020 |  |
| keltner_breakout@v5 | anytime | 10Y | 35906 | -2439.9 | -0.068 ±0.014 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v5 | 5Y | 2976 (117 + 996 unpaired) | +0.103 | -0.115 | -0.006 | +0.039 | 0.001 | beats the placebo |
| keltner_breakout@v5 | 10Y | 5454 (220 + 1979 unpaired) | +0.069 | -0.166 | -0.048 | -0.016 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v5 (timing) | 5Y | 3093 | 19146 | +0.088 | -0.024 | -0.022 | +0.025 | 0.001 | beats any moment |
| keltner_breakout@v5 (timing) | 10Y | 5674 | 35906 | +0.066 | -0.068 | -0.069 | -0.035 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v5 | base | BTCUSD | H1 | 5Y | 436 | +43.3 | +0.099 ±0.191 | 1.149 | 24.7 |  |
| keltner_breakout@v5 | base | BTCUSD | H1 | 10Y | 708 | +49.9 | +0.071 ±0.155 | 1.103 | 24.7 | ! |
| keltner_breakout@v5 | base | BTCUSD | H4 | 5Y | 124 | +72.4 | +0.584 ±0.453 | 2.016 | 8.1 |  |
| keltner_breakout@v5 | base | BTCUSD | H4 | 10Y | 237 | +118.0 | +0.498 ±0.305 | 1.825 | 12.0 | ! |
| keltner_breakout@v5 | base | XAUUSD | H1 | 5Y | 498 | +25.6 | +0.051 ±0.152 | 1.079 | 69.9 |  |
| keltner_breakout@v5 | base | XAUUSD | H1 | 10Y | 903 | +63.4 | +0.070 ±0.117 | 1.107 | 69.9 |  |
| keltner_breakout@v5 | base | XAUUSD | H4 | 5Y | 172 | +24.5 | +0.143 ±0.223 | 1.267 | 26.0 |  |
| keltner_breakout@v5 | base | XAUUSD | H4 | 10Y | 314 | +31.9 | +0.102 ±0.180 | 1.176 | 30.1 |  |
| keltner_breakout@v5 | base | NAS100 | H1 | 5Y | 474 | +88.6 | +0.187 ±0.158 | 1.317 | 47.7 |  |
| keltner_breakout@v5 | base | NAS100 | H1 | 10Y | 968 | +61.4 | +0.063 ±0.100 | 1.105 | 49.7 |  |
| keltner_breakout@v5 | base | NAS100 | H4 | 5Y | 176 | +28.1 | +0.159 ±0.192 | 1.327 | 15.3 |  |
| keltner_breakout@v5 | base | NAS100 | H4 | 10Y | 354 | +4.8 | +0.014 ±0.128 | 1.025 | 25.9 |  |
| keltner_breakout@v5 | base | XTIUSD | H1 | 5Y | 507 | -100.5 | -0.198 ±0.116 | 0.708 | 107.8 |  |
| keltner_breakout@v5 | base | XTIUSD | H1 | 10Y | 836 | -106.2 | -0.127 ±0.099 | 0.811 | 126.4 | ! |
| keltner_breakout@v5 | base | XTIUSD | H4 | 5Y | 145 | -10.5 | -0.072 ±0.266 | 0.883 | 34.4 |  |
| keltner_breakout@v5 | base | XTIUSD | H4 | 10Y | 256 | -18.1 | -0.071 ±0.184 | 0.889 | 47.7 | ! |
| keltner_breakout@v5 | base | GER40 | H1 | 5Y | 424 | +69.5 | +0.164 ±0.180 | 1.266 | 21.5 |  |
| keltner_breakout@v5 | base | GER40 | H1 | 10Y | 834 | +92.2 | +0.111 ±0.124 | 1.173 | 51.3 |  |
| keltner_breakout@v5 | base | GER40 | H4 | 5Y | 137 | +31.9 | +0.233 ±0.255 | 1.436 | 13.1 |  |
| keltner_breakout@v5 | base | GER40 | H4 | 10Y | 264 | +75.1 | +0.284 ±0.185 | 1.549 | 17.0 |  |
| keltner_breakout@v5 | flip | BTCUSD | H1 | 5Y | 554 | -43.0 | -0.078 ±0.104 | 0.886 | 66.7 |  |
| keltner_breakout@v5 | flip | BTCUSD | H1 | 10Y | 951 | -281.9 | -0.296 ±0.073 | 0.617 | 293.5 | ! |
| keltner_breakout@v5 | flip | BTCUSD | H4 | 5Y | 162 | -23.5 | -0.145 ±0.188 | 0.79 | 38.0 |  |
| keltner_breakout@v5 | flip | BTCUSD | H4 | 10Y | 321 | -100.0 | -0.311 ±0.121 | 0.58 | 109.8 | ! |
| keltner_breakout@v5 | flip | XAUUSD | H1 | 5Y | 649 | -38.2 | -0.059 ±0.097 | 0.913 | 46.2 |  |
| keltner_breakout@v5 | flip | XAUUSD | H1 | 10Y | 1202 | -122.4 | -0.102 ±0.070 | 0.853 | 123.6 |  |
| keltner_breakout@v5 | flip | XAUUSD | H4 | 5Y | 216 | -58.2 | -0.269 ±0.140 | 0.607 | 66.7 |  |
| keltner_breakout@v5 | flip | XAUUSD | H4 | 10Y | 384 | -74.7 | -0.195 ±0.114 | 0.712 | 78.2 |  |
| keltner_breakout@v5 | flip | NAS100 | H1 | 5Y | 623 | -56.1 | -0.090 ±0.102 | 0.867 | 77.0 |  |
| keltner_breakout@v5 | flip | NAS100 | H1 | 10Y | 1290 | -195.7 | -0.152 ±0.068 | 0.785 | 212.4 |  |
| keltner_breakout@v5 | flip | NAS100 | H4 | 5Y | 208 | -36.6 | -0.176 ±0.161 | 0.733 | 45.0 |  |
| keltner_breakout@v5 | flip | NAS100 | H4 | 10Y | 423 | -46.5 | -0.110 ±0.120 | 0.827 | 62.6 |  |
| keltner_breakout@v5 | flip | XTIUSD | H1 | 5Y | 642 | -67.3 | -0.105 ±0.092 | 0.843 | 87.9 |  |
| keltner_breakout@v5 | flip | XTIUSD | H1 | 10Y | 1095 | -175.4 | -0.160 ±0.069 | 0.77 | 199.3 | ! |
| keltner_breakout@v5 | flip | XTIUSD | H4 | 5Y | 171 | -24.3 | -0.142 ±0.179 | 0.788 | 34.0 |  |
| keltner_breakout@v5 | flip | XTIUSD | H4 | 10Y | 303 | -52.8 | -0.174 ±0.128 | 0.739 | 57.4 | ! |
| keltner_breakout@v5 | flip | GER40 | H1 | 5Y | 580 | -139.4 | -0.240 ±0.094 | 0.668 | 142.6 |  |
| keltner_breakout@v5 | flip | GER40 | H1 | 10Y | 1135 | -131.1 | -0.116 ±0.071 | 0.833 | 156.4 |  |
| keltner_breakout@v5 | flip | GER40 | H4 | 5Y | 167 | -18.0 | -0.108 ±0.169 | 0.827 | 27.7 |  |
| keltner_breakout@v5 | flip | GER40 | H4 | 10Y | 329 | -54.5 | -0.166 ±0.122 | 0.747 | 57.2 |  |
| keltner_breakout@v5 | anytime | BTCUSD | H1 | 5Y | 2465 | -155.3 | -0.063 ±0.058 | 0.887 | 181.6 |  |
| keltner_breakout@v5 | anytime | BTCUSD | H1 | 10Y | 4242 | -614.3 | -0.145 ±0.045 | 0.764 | 621.8 | ! |
| keltner_breakout@v5 | anytime | BTCUSD | H4 | 5Y | 1498 | -85.6 | -0.057 ±0.069 | 0.892 | 102.5 |  |
| keltner_breakout@v5 | anytime | BTCUSD | H4 | 10Y | 2497 | -353.3 | -0.142 ±0.054 | 0.765 | 368.4 | ! |
| keltner_breakout@v5 | anytime | XAUUSD | H1 | 5Y | 2400 | +93.1 | +0.039 ±0.063 | 1.073 | 152.7 |  |
| keltner_breakout@v5 | anytime | XAUUSD | H1 | 10Y | 4814 | -111.9 | -0.023 ±0.043 | 0.958 | 342.2 |  |
| keltner_breakout@v5 | anytime | XAUUSD | H4 | 5Y | 1408 | +54.0 | +0.038 ±0.069 | 1.077 | 85.6 |  |
| keltner_breakout@v5 | anytime | XAUUSD | H4 | 10Y | 2809 | -63.3 | -0.023 ±0.048 | 0.956 | 199.7 |  |
| keltner_breakout@v5 | anytime | NAS100 | H1 | 5Y | 2367 | +34.2 | +0.014 ±0.063 | 1.027 | 54.1 |  |
| keltner_breakout@v5 | anytime | NAS100 | H1 | 10Y | 4699 | -264.9 | -0.056 ±0.041 | 0.899 | 331.4 |  |
| keltner_breakout@v5 | anytime | NAS100 | H4 | 5Y | 1368 | +37.3 | +0.027 ±0.069 | 1.051 | 56.0 |  |
| keltner_breakout@v5 | anytime | NAS100 | H4 | 10Y | 2678 | -36.5 | -0.014 ±0.047 | 0.975 | 107.7 |  |
| keltner_breakout@v5 | anytime | XTIUSD | H1 | 5Y | 2412 | -207.6 | -0.086 ±0.056 | 0.852 | 266.8 |  |
| keltner_breakout@v5 | anytime | XTIUSD | H1 | 10Y | 4181 | -453.9 | -0.109 ±0.042 | 0.815 | 517.9 | ! |
| keltner_breakout@v5 | anytime | XTIUSD | H4 | 5Y | 1428 | -84.0 | -0.059 ±0.062 | 0.891 | 124.3 |  |
| keltner_breakout@v5 | anytime | XTIUSD | H4 | 10Y | 2464 | -151.5 | -0.061 ±0.047 | 0.886 | 184.8 | ! |
| keltner_breakout@v5 | anytime | GER40 | H1 | 5Y | 2328 | -94.6 | -0.041 ±0.066 | 0.93 | 119.6 |  |
| keltner_breakout@v5 | anytime | GER40 | H1 | 10Y | 4642 | -262.9 | -0.057 ±0.044 | 0.902 | 288.6 |  |
| keltner_breakout@v5 | anytime | GER40 | H4 | 5Y | 1472 | -43.1 | -0.029 ±0.064 | 0.944 | 88.8 |  |
| keltner_breakout@v5 | anytime | GER40 | H4 | 10Y | 2880 | -127.4 | -0.044 ±0.045 | 0.916 | 171.5 |  |

Data warnings:
- keltner_breakout@v5|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
