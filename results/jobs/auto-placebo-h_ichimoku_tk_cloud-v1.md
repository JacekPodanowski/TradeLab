# JOB auto-placebo-h_ichimoku_tk_cloud-v1 | placebo | h_ichimoku_tk_cloud@v1 | 2026-10-17 02:51 UTC | 80 runs in 253s
Q: Does h_ichimoku_tk_cloud@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | base | 5Y | 3834 | +173.9 | +0.045 ±0.042 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | base | 10Y | 7282 | +146.5 | +0.020 ±0.030 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | flip | 5Y | 3965 | -300.9 | -0.076 ±0.025 |  |
| h_ichimoku_tk_cloud@v1 | flip | 10Y | 7520 | -888.9 | -0.118 ±0.018 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | 5Y | 86325 | -2786.5 | -0.032 ±0.003 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | 10Y | 168040 | -9168.2 | -0.055 ±0.002 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | 5Y | 104047 | -4691.5 | -0.045 ±0.003 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | 10Y | 202260 | -14900.9 | -0.074 ±0.002 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | 5Y | 3818 (16 + 147 unpaired) | +0.045 | -0.077 | -0.016 | +0.014 | 0.001 | beats the placebo |
| h_ichimoku_tk_cloud@v1 | 10Y | 7251 (31 + 269 unpaired) | +0.020 | -0.119 | -0.049 | -0.029 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 (timing) | 5Y | 3834 | 190372 | +0.045 | -0.039 | -0.038 | -0.023 | 0.001 | beats any moment |
| h_ichimoku_tk_cloud@v1 (timing) | 10Y | 7282 | 370300 | +0.020 | -0.065 | -0.063 | -0.052 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H1 | 5Y | 597 | +19.0 | +0.032 ±0.100 | 1.068 | 38.2 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H1 | 10Y | 1199 | +41.6 | +0.035 ±0.073 | 1.074 | 60.2 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H4 | 5Y | 145 | +20.6 | +0.142 ±0.232 | 1.295 | 21.9 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H4 | 10Y | 284 | +23.5 | +0.083 ±0.150 | 1.18 | 21.9 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H1 | 5Y | 640 | -25.1 | -0.039 ±0.085 | 0.918 | 39.7 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H1 | 10Y | 1279 | -108.8 | -0.085 ±0.059 | 0.831 | 108.8 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H4 | 5Y | 141 | +24.8 | +0.176 ±0.183 | 1.441 | 11.1 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H4 | 10Y | 283 | +18.1 | +0.064 ±0.125 | 1.143 | 24.7 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H1 | 5Y | 643 | -45.1 | -0.070 ±0.088 | 0.856 | 54.2 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H1 | 10Y | 1223 | -20.2 | -0.017 ±0.066 | 0.965 | 54.2 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H4 | 5Y | 157 | +2.6 | +0.017 ±0.164 | 1.037 | 12.0 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H4 | 10Y | 287 | -11.7 | -0.041 ±0.124 | 0.916 | 30.4 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H1 | 5Y | 561 | +96.4 | +0.172 ±0.127 | 1.381 | 21.3 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H1 | 10Y | 1131 | +96.1 | +0.085 ±0.081 | 1.185 | 57.7 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H4 | 5Y | 147 | +22.6 | +0.153 ±0.210 | 1.336 | 11.0 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H4 | 10Y | 281 | +37.9 | +0.135 ±0.147 | 1.296 | 13.5 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H1 | 5Y | 650 | +22.4 | +0.034 ±0.114 | 1.076 | 25.3 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H1 | 10Y | 1076 | +14.9 | +0.014 ±0.090 | 1.028 | 42.2 | ! |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H4 | 5Y | 153 | +35.7 | +0.233 ±0.268 | 1.585 | 8.7 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H4 | 10Y | 239 | +55.1 | +0.231 ±0.213 | 1.512 | 18.6 | ! |
| h_ichimoku_tk_cloud@v1 | flip | XAUUSD | H1 | 5Y | 609 | -25.3 | -0.042 ±0.062 | 0.904 | 29.2 |  |
| h_ichimoku_tk_cloud@v1 | flip | XAUUSD | H1 | 10Y | 1231 | -104.8 | -0.085 ±0.043 | 0.811 | 106.5 |  |
| h_ichimoku_tk_cloud@v1 | flip | XAUUSD | H4 | 5Y | 146 | -11.6 | -0.080 ±0.124 | 0.828 | 13.6 |  |
| h_ichimoku_tk_cloud@v1 | flip | XAUUSD | H4 | 10Y | 287 | -35.3 | -0.123 ±0.085 | 0.736 | 36.9 |  |
| h_ichimoku_tk_cloud@v1 | flip | NAS100 | H1 | 5Y | 682 | -42.2 | -0.062 ±0.064 | 0.872 | 52.9 |  |
| h_ichimoku_tk_cloud@v1 | flip | NAS100 | H1 | 10Y | 1347 | -123.7 | -0.092 ±0.043 | 0.807 | 135.8 |  |
| h_ichimoku_tk_cloud@v1 | flip | NAS100 | H4 | 5Y | 146 | -29.0 | -0.198 ±0.128 | 0.631 | 31.6 |  |
| h_ichimoku_tk_cloud@v1 | flip | NAS100 | H4 | 10Y | 296 | -55.5 | -0.187 ±0.091 | 0.652 | 59.9 |  |
| h_ichimoku_tk_cloud@v1 | flip | EURUSD | H1 | 5Y | 669 | -21.6 | -0.032 ±0.060 | 0.925 | 34.0 |  |
| h_ichimoku_tk_cloud@v1 | flip | EURUSD | H1 | 10Y | 1280 | -98.6 | -0.077 ±0.043 | 0.83 | 106.8 |  |
| h_ichimoku_tk_cloud@v1 | flip | EURUSD | H4 | 5Y | 161 | -14.9 | -0.092 ±0.120 | 0.806 | 19.0 |  |
| h_ichimoku_tk_cloud@v1 | flip | EURUSD | H4 | 10Y | 292 | +0.8 | +0.003 ±0.093 | 1.006 | 22.5 |  |
| h_ichimoku_tk_cloud@v1 | flip | USDJPY | H1 | 5Y | 580 | -82.0 | -0.141 ±0.063 | 0.71 | 84.2 |  |
| h_ichimoku_tk_cloud@v1 | flip | USDJPY | H1 | 10Y | 1161 | -154.0 | -0.133 ±0.044 | 0.719 | 156.4 |  |
| h_ichimoku_tk_cloud@v1 | flip | USDJPY | H4 | 5Y | 151 | -11.1 | -0.073 ±0.135 | 0.85 | 23.1 |  |
| h_ichimoku_tk_cloud@v1 | flip | USDJPY | H4 | 10Y | 287 | -25.2 | -0.088 ±0.094 | 0.817 | 27.6 |  |
| h_ichimoku_tk_cloud@v1 | flip | BTCUSD | H1 | 5Y | 664 | -32.8 | -0.049 ±0.061 | 0.883 | 54.8 |  |
| h_ichimoku_tk_cloud@v1 | flip | BTCUSD | H1 | 10Y | 1096 | -216.5 | -0.198 ±0.047 | 0.606 | 237.2 | ! |
| h_ichimoku_tk_cloud@v1 | flip | BTCUSD | H4 | 5Y | 157 | -30.4 | -0.194 ±0.111 | 0.597 | 32.7 |  |
| h_ichimoku_tk_cloud@v1 | flip | BTCUSD | H4 | 10Y | 243 | -76.2 | -0.314 ±0.092 | 0.438 | 76.5 | ! |
| h_ichimoku_tk_cloud@v1 | anytime_long | XAUUSD | H1 | 5Y | 13105 | -265.0 | -0.020 ±0.008 | 0.867 | 343.7 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | XAUUSD | H1 | 10Y | 26941 | -1088.0 | -0.040 ±0.006 | 0.747 | 1161.7 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | XAUUSD | H4 | 5Y | 3417 | -2.9 | -0.001 ±0.017 | 0.994 | 75.5 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | XAUUSD | H4 | 10Y | 7140 | -161.0 | -0.023 ±0.011 | 0.851 | 226.5 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | NAS100 | H1 | 5Y | 12318 | -364.6 | -0.030 ±0.009 | 0.822 | 379.4 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | NAS100 | H1 | 10Y | 23565 | -1414.2 | -0.060 ±0.006 | 0.678 | 1418.5 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | NAS100 | H4 | 5Y | 3126 | -29.6 | -0.009 ±0.017 | 0.942 | 43.2 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | NAS100 | H4 | 10Y | 5740 | -150.3 | -0.026 ±0.013 | 0.851 | 158.8 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | EURUSD | H1 | 5Y | 15524 | -756.5 | -0.049 ±0.007 | 0.7 | 769.6 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | EURUSD | H1 | 10Y | 31116 | -1484.1 | -0.048 ±0.005 | 0.703 | 1489.3 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | EURUSD | H4 | 5Y | 4017 | -119.1 | -0.030 ±0.012 | 0.8 | 128.1 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | EURUSD | H4 | 10Y | 7923 | -222.6 | -0.028 ±0.009 | 0.811 | 224.0 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | USDJPY | H1 | 5Y | 12830 | -410.9 | -0.032 ±0.009 | 0.809 | 415.2 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | USDJPY | H1 | 10Y | 27421 | -1366.9 | -0.050 ±0.006 | 0.709 | 1371.3 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | USDJPY | H4 | 5Y | 3192 | -13.4 | -0.004 ±0.016 | 0.973 | 36.3 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | USDJPY | H4 | 10Y | 6903 | -150.1 | -0.022 ±0.011 | 0.863 | 156.7 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | BTCUSD | H1 | 5Y | 14982 | -731.5 | -0.049 ±0.008 | 0.7 | 735.6 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | BTCUSD | H1 | 10Y | 24946 | -2732.8 | -0.110 ±0.006 | 0.474 | 2734.9 | ! |
| h_ichimoku_tk_cloud@v1 | anytime_long | BTCUSD | H4 | 5Y | 3814 | -93.2 | -0.024 ±0.017 | 0.845 | 96.2 |  |
| h_ichimoku_tk_cloud@v1 | anytime_long | BTCUSD | H4 | 10Y | 6345 | -398.3 | -0.063 ±0.013 | 0.66 | 400.8 | ! |
| h_ichimoku_tk_cloud@v1 | anytime_short | XAUUSD | H1 | 5Y | 16301 | -728.1 | -0.045 ±0.006 | 0.712 | 742.8 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | XAUUSD | H1 | 10Y | 31814 | -1742.4 | -0.055 ±0.004 | 0.66 | 1759.1 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | XAUUSD | H4 | 5Y | 4361 | -197.3 | -0.045 ±0.011 | 0.712 | 205.6 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | XAUUSD | H4 | 10Y | 8397 | -417.1 | -0.050 ±0.008 | 0.692 | 425.6 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | NAS100 | H1 | 5Y | 17015 | -728.9 | -0.043 ±0.007 | 0.723 | 740.1 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | NAS100 | H1 | 10Y | 34992 | -3182.0 | -0.091 ±0.005 | 0.517 | 3193.1 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | NAS100 | H4 | 5Y | 4624 | -143.1 | -0.031 ±0.012 | 0.79 | 148.8 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | NAS100 | H4 | 10Y | 9743 | -617.3 | -0.063 ±0.008 | 0.618 | 623.6 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | EURUSD | H1 | 5Y | 15210 | -627.0 | -0.041 ±0.007 | 0.742 | 628.8 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | EURUSD | H1 | 10Y | 30239 | -1328.0 | -0.044 ±0.005 | 0.729 | 1330.2 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | EURUSD | H4 | 5Y | 3801 | -82.8 | -0.022 ±0.014 | 0.857 | 96.7 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | EURUSD | H4 | 10Y | 7704 | -187.1 | -0.024 ±0.010 | 0.842 | 193.7 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | USDJPY | H1 | 5Y | 17900 | -1044.8 | -0.058 ±0.006 | 0.641 | 1052.8 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | USDJPY | H1 | 10Y | 33927 | -2217.8 | -0.065 ±0.005 | 0.613 | 2230.6 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | USDJPY | H4 | 5Y | 4636 | -217.7 | -0.047 ±0.011 | 0.692 | 224.3 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | USDJPY | H4 | 10Y | 8725 | -384.5 | -0.044 ±0.008 | 0.713 | 394.1 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | BTCUSD | H1 | 5Y | 16112 | -808.0 | -0.050 ±0.007 | 0.691 | 822.5 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | BTCUSD | H1 | 10Y | 29230 | -4166.5 | -0.143 ±0.006 | 0.388 | 4173.5 | ! |
| h_ichimoku_tk_cloud@v1 | anytime_short | BTCUSD | H4 | 5Y | 4087 | -113.9 | -0.028 ±0.014 | 0.817 | 149.0 |  |
| h_ichimoku_tk_cloud@v1 | anytime_short | BTCUSD | H4 | 10Y | 7489 | -658.3 | -0.088 ±0.010 | 0.542 | 681.9 | ! |

Data warnings:
- h_ichimoku_tk_cloud@v1|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
