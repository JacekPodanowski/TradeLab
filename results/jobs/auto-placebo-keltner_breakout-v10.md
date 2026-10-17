# JOB auto-placebo-keltner_breakout-v10 | placebo | keltner_breakout@v10 | 2026-10-17 01:01 UTC | 80 runs in 792s
Q: Does keltner_breakout@v10's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v10 | base | 5Y | 1728 | +159.2 | +0.092 ±0.066 | screen ✓ |
| keltner_breakout@v10 | base | 10Y | 3139 | +232.9 | +0.074 ±0.048 | screen ✓ |
| keltner_breakout@v10 | flip | 5Y | 2264 | -259.6 | -0.115 ±0.042 |  |
| keltner_breakout@v10 | flip | 10Y | 4129 | -655.5 | -0.159 ±0.030 |  |
| keltner_breakout@v10 | anytime_long | 5Y | 10972 | -56.6 | -0.005 ±0.021 |  |
| keltner_breakout@v10 | anytime_long | 10Y | 21184 | -737.5 | -0.035 ±0.015 |  |
| keltner_breakout@v10 | anytime_short | 5Y | 5088 | -445.1 | -0.087 ±0.029 |  |
| keltner_breakout@v10 | anytime_short | 10Y | 9646 | -1298.2 | -0.135 ±0.021 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v10 | 5Y | 1692 (36 + 572 unpaired) | +0.081 | -0.144 | -0.030 | +0.020 | 0.001 | beats the placebo |
| keltner_breakout@v10 | 10Y | 3083 (56 + 1046 unpaired) | +0.071 | -0.183 | -0.055 | -0.020 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v10 (timing) | 5Y | 1728 | 16060 | +0.092 | -0.031 | -0.030 | +0.021 | 0.001 | beats any moment |
| keltner_breakout@v10 (timing) | 10Y | 3139 | 30830 | +0.074 | -0.066 | -0.063 | -0.028 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v10 | base | BTCUSD | H1 | 5Y | 234 | +39.3 | +0.168 ±0.207 | 1.343 | 15.1 |  |
| keltner_breakout@v10 | base | BTCUSD | H1 | 10Y | 403 | +55.9 | +0.139 ±0.161 | 1.259 | 25.1 | ! |
| keltner_breakout@v10 | base | BTCUSD | H4 | 5Y | 72 | +34.7 | +0.482 ±0.417 | 1.952 | 5.2 | n<100 |
| keltner_breakout@v10 | base | BTCUSD | H4 | 10Y | 145 | +57.5 | +0.396 ±0.290 | 1.737 | 7.1 | ! |
| keltner_breakout@v10 | base | XAUUSD | H1 | 5Y | 302 | -3.6 | -0.012 ±0.138 | 0.978 | 52.4 |  |
| keltner_breakout@v10 | base | XAUUSD | H1 | 10Y | 501 | +8.7 | +0.017 ±0.116 | 1.032 | 52.4 |  |
| keltner_breakout@v10 | base | XAUUSD | H4 | 5Y | 110 | -3.1 | -0.028 ±0.198 | 0.94 | 24.1 |  |
| keltner_breakout@v10 | base | XAUUSD | H4 | 10Y | 171 | +10.0 | +0.058 ±0.179 | 1.123 | 25.1 |  |
| keltner_breakout@v10 | base | NAS100 | H1 | 5Y | 315 | +34.1 | +0.108 ±0.157 | 1.199 | 22.6 |  |
| keltner_breakout@v10 | base | NAS100 | H1 | 10Y | 555 | +22.7 | +0.041 ±0.109 | 1.076 | 36.0 |  |
| keltner_breakout@v10 | base | NAS100 | H4 | 5Y | 104 | +6.7 | +0.065 ±0.181 | 1.157 | 9.8 |  |
| keltner_breakout@v10 | base | NAS100 | H4 | 10Y | 180 | +6.8 | +0.038 ±0.138 | 1.086 | 9.8 |  |
| keltner_breakout@v10 | base | XTIUSD | H1 | 5Y | 241 | -5.2 | -0.022 ±0.161 | 0.959 | 24.2 |  |
| keltner_breakout@v10 | base | XTIUSD | H1 | 10Y | 450 | -28.8 | -0.064 ±0.116 | 0.886 | 50.1 | ! |
| keltner_breakout@v10 | base | XTIUSD | H4 | 5Y | 68 | -2.8 | -0.041 ±0.335 | 0.927 | 13.9 | n<100 |
| keltner_breakout@v10 | base | XTIUSD | H4 | 10Y | 139 | +0.6 | +0.004 ±0.213 | 1.008 | 20.9 | ! |
| keltner_breakout@v10 | base | GER40 | H1 | 5Y | 207 | +50.6 | +0.245 ±0.226 | 1.487 | 15.5 |  |
| keltner_breakout@v10 | base | GER40 | H1 | 10Y | 441 | +72.9 | +0.165 ±0.139 | 1.314 | 17.5 |  |
| keltner_breakout@v10 | base | GER40 | H4 | 5Y | 75 | +8.5 | +0.114 ±0.269 | 1.231 | 7.8 | n<100 |
| keltner_breakout@v10 | base | GER40 | H4 | 10Y | 154 | +26.6 | +0.172 ±0.193 | 1.381 | 8.0 |  |
| keltner_breakout@v10 | flip | BTCUSD | H1 | 5Y | 303 | -46.0 | -0.152 ±0.111 | 0.752 | 47.9 |  |
| keltner_breakout@v10 | flip | BTCUSD | H1 | 10Y | 542 | -151.3 | -0.279 ±0.078 | 0.577 | 151.3 | ! |
| keltner_breakout@v10 | flip | BTCUSD | H4 | 5Y | 91 | -9.0 | -0.099 ±0.202 | 0.829 | 15.4 | n<100 |
| keltner_breakout@v10 | flip | BTCUSD | H4 | 10Y | 181 | -38.7 | -0.214 ±0.133 | 0.638 | 41.8 | ! |
| keltner_breakout@v10 | flip | XAUUSD | H1 | 5Y | 401 | -30.6 | -0.076 ±0.101 | 0.871 | 51.9 |  |
| keltner_breakout@v10 | flip | XAUUSD | H1 | 10Y | 681 | -97.1 | -0.143 ±0.076 | 0.769 | 97.7 |  |
| keltner_breakout@v10 | flip | XAUUSD | H4 | 5Y | 134 | -13.4 | -0.100 ±0.163 | 0.818 | 25.0 |  |
| keltner_breakout@v10 | flip | XAUUSD | H4 | 10Y | 214 | -32.1 | -0.150 ±0.127 | 0.741 | 34.9 |  |
| keltner_breakout@v10 | flip | NAS100 | H1 | 5Y | 435 | -19.2 | -0.044 ±0.104 | 0.925 | 39.6 |  |
| keltner_breakout@v10 | flip | NAS100 | H1 | 10Y | 747 | -75.3 | -0.101 ±0.077 | 0.836 | 94.8 |  |
| keltner_breakout@v10 | flip | NAS100 | H4 | 5Y | 121 | -7.5 | -0.062 ±0.182 | 0.881 | 23.1 |  |
| keltner_breakout@v10 | flip | NAS100 | H4 | 10Y | 221 | -36.2 | -0.164 ±0.123 | 0.706 | 49.7 |  |
| keltner_breakout@v10 | flip | XTIUSD | H1 | 5Y | 315 | -38.5 | -0.122 ±0.115 | 0.801 | 49.8 |  |
| keltner_breakout@v10 | flip | XTIUSD | H1 | 10Y | 591 | -98.0 | -0.166 ±0.080 | 0.734 | 106.4 | ! |
| keltner_breakout@v10 | flip | XTIUSD | H4 | 5Y | 84 | -12.1 | -0.145 ±0.190 | 0.737 | 17.8 | n<100 |
| keltner_breakout@v10 | flip | XTIUSD | H4 | 10Y | 171 | -30.3 | -0.177 ±0.132 | 0.688 | 31.0 | ! |
| keltner_breakout@v10 | flip | GER40 | H1 | 5Y | 285 | -77.0 | -0.270 ±0.111 | 0.596 | 81.4 |  |
| keltner_breakout@v10 | flip | GER40 | H1 | 10Y | 594 | -80.0 | -0.135 ±0.083 | 0.785 | 95.0 |  |
| keltner_breakout@v10 | flip | GER40 | H4 | 5Y | 95 | -6.1 | -0.064 ±0.168 | 0.863 | 16.4 | n<100 |
| keltner_breakout@v10 | flip | GER40 | H4 | 10Y | 187 | -16.5 | -0.088 ±0.126 | 0.825 | 20.5 |  |
| keltner_breakout@v10 | anytime_long | BTCUSD | H1 | 5Y | 1406 | -56.7 | -0.040 ±0.057 | 0.906 | 61.4 |  |
| keltner_breakout@v10 | anytime_long | BTCUSD | H1 | 10Y | 2624 | -190.5 | -0.073 ±0.044 | 0.843 | 205.7 | ! |
| keltner_breakout@v10 | anytime_long | BTCUSD | H4 | 5Y | 759 | -6.3 | -0.008 ±0.079 | 0.979 | 35.0 |  |
| keltner_breakout@v10 | anytime_long | BTCUSD | H4 | 10Y | 1383 | -72.8 | -0.053 ±0.057 | 0.88 | 104.5 | ! |
| keltner_breakout@v10 | anytime_long | XAUUSD | H1 | 5Y | 1783 | +45.9 | +0.026 ±0.055 | 1.06 | 106.2 |  |
| keltner_breakout@v10 | anytime_long | XAUUSD | H1 | 10Y | 3101 | +14.2 | +0.005 ±0.041 | 1.011 | 131.2 |  |
| keltner_breakout@v10 | anytime_long | XAUUSD | H4 | 5Y | 933 | +47.3 | +0.051 ±0.065 | 1.135 | 64.9 |  |
| keltner_breakout@v10 | anytime_long | XAUUSD | H4 | 10Y | 1612 | +22.8 | +0.014 ±0.049 | 1.037 | 80.4 |  |
| keltner_breakout@v10 | anytime_long | NAS100 | H1 | 5Y | 1853 | +30.6 | +0.017 ±0.054 | 1.038 | 41.0 |  |
| keltner_breakout@v10 | anytime_long | NAS100 | H1 | 10Y | 3620 | -93.5 | -0.026 ±0.037 | 0.943 | 151.2 |  |
| keltner_breakout@v10 | anytime_long | NAS100 | H4 | 5Y | 917 | +25.7 | +0.028 ±0.065 | 1.067 | 24.9 |  |
| keltner_breakout@v10 | anytime_long | NAS100 | H4 | 10Y | 1806 | -5.9 | -0.003 ±0.045 | 0.992 | 46.8 |  |
| keltner_breakout@v10 | anytime_long | XTIUSD | H1 | 5Y | 734 | -78.0 | -0.106 ±0.077 | 0.782 | 100.8 |  |
| keltner_breakout@v10 | anytime_long | XTIUSD | H1 | 10Y | 1562 | -134.2 | -0.086 ±0.053 | 0.818 | 154.3 | ! |
| keltner_breakout@v10 | anytime_long | XTIUSD | H4 | 5Y | 396 | -36.8 | -0.093 ±0.082 | 0.786 | 48.8 |  |
| keltner_breakout@v10 | anytime_long | XTIUSD | H4 | 10Y | 830 | -51.2 | -0.062 ±0.059 | 0.853 | 60.6 | ! |
| keltner_breakout@v10 | anytime_long | GER40 | H1 | 5Y | 1413 | -31.1 | -0.022 ±0.068 | 0.954 | 61.7 |  |
| keltner_breakout@v10 | anytime_long | GER40 | H1 | 10Y | 2987 | -180.9 | -0.061 ±0.043 | 0.873 | 234.6 |  |
| keltner_breakout@v10 | anytime_long | GER40 | H4 | 5Y | 778 | +2.8 | +0.004 ±0.070 | 1.009 | 30.1 |  |
| keltner_breakout@v10 | anytime_long | GER40 | H4 | 10Y | 1659 | -45.3 | -0.027 ±0.046 | 0.933 | 90.6 |  |
| keltner_breakout@v10 | anytime_short | BTCUSD | H1 | 5Y | 623 | -72.6 | -0.117 ±0.088 | 0.76 | 89.1 |  |
| keltner_breakout@v10 | anytime_short | BTCUSD | H1 | 10Y | 1192 | -331.3 | -0.278 ±0.065 | 0.534 | 336.4 | ! |
| keltner_breakout@v10 | anytime_short | BTCUSD | H4 | 5Y | 331 | -22.1 | -0.067 ±0.105 | 0.842 | 41.1 |  |
| keltner_breakout@v10 | anytime_short | BTCUSD | H4 | 10Y | 617 | -131.3 | -0.213 ±0.085 | 0.609 | 135.7 | ! |
| keltner_breakout@v10 | anytime_short | XAUUSD | H1 | 5Y | 601 | -84.1 | -0.140 ±0.083 | 0.714 | 84.5 |  |
| keltner_breakout@v10 | anytime_short | XAUUSD | H1 | 10Y | 1184 | -148.5 | -0.125 ±0.061 | 0.746 | 158.9 |  |
| keltner_breakout@v10 | anytime_short | XAUUSD | H4 | 5Y | 311 | -35.9 | -0.116 ±0.096 | 0.725 | 37.3 |  |
| keltner_breakout@v10 | anytime_short | XAUUSD | H4 | 10Y | 629 | -76.3 | -0.121 ±0.069 | 0.718 | 84.6 |  |
| keltner_breakout@v10 | anytime_short | NAS100 | H1 | 5Y | 483 | -26.3 | -0.055 ±0.093 | 0.88 | 39.9 |  |
| keltner_breakout@v10 | anytime_short | NAS100 | H1 | 10Y | 582 | -56.6 | -0.097 ±0.082 | 0.793 | 66.7 |  |
| keltner_breakout@v10 | anytime_short | NAS100 | H4 | 5Y | 244 | -8.3 | -0.034 ±0.121 | 0.92 | 19.2 |  |
| keltner_breakout@v10 | anytime_short | NAS100 | H4 | 10Y | 306 | -28.1 | -0.092 ±0.102 | 0.791 | 30.7 |  |
| keltner_breakout@v10 | anytime_short | XTIUSD | H1 | 5Y | 1225 | -122.2 | -0.100 ±0.063 | 0.795 | 122.2 |  |
| keltner_breakout@v10 | anytime_short | XTIUSD | H1 | 10Y | 2172 | -251.3 | -0.116 ±0.048 | 0.763 | 259.9 | ! |
| keltner_breakout@v10 | anytime_short | XTIUSD | H4 | 5Y | 635 | -51.3 | -0.081 ±0.075 | 0.814 | 52.0 |  |
| keltner_breakout@v10 | anytime_short | XTIUSD | H4 | 10Y | 1132 | -101.6 | -0.090 ±0.057 | 0.796 | 108.0 | ! |
| keltner_breakout@v10 | anytime_short | GER40 | H1 | 5Y | 418 | -11.0 | -0.026 ±0.115 | 0.942 | 32.1 |  |
| keltner_breakout@v10 | anytime_short | GER40 | H1 | 10Y | 1180 | -120.9 | -0.102 ±0.064 | 0.79 | 128.5 |  |
| keltner_breakout@v10 | anytime_short | GER40 | H4 | 5Y | 217 | -11.2 | -0.052 ±0.118 | 0.869 | 25.6 |  |
| keltner_breakout@v10 | anytime_short | GER40 | H4 | 10Y | 652 | -52.3 | -0.080 ±0.071 | 0.804 | 61.3 |  |

Data warnings:
- keltner_breakout@v10|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|anytime_long|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|anytime_long|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|anytime_short|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|anytime_short|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
