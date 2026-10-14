# JOB auto-placebo-keltner_breakout-v7 | placebo | keltner_breakout@v7 | 2026-10-14 13:06 UTC | 80 runs in 203s
Q: Does keltner_breakout@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v7 | base | 5Y | 3667 | +146.8 | +0.040 ±0.044 | screen ✓ |
| keltner_breakout@v7 | base | 10Y | 6812 | +103.5 | +0.015 ±0.032 |  |
| keltner_breakout@v7 | flip | 5Y | 4727 | -558.1 | -0.118 ±0.028 |  |
| keltner_breakout@v7 | flip | 10Y | 8829 | -1336.6 | -0.151 ±0.020 |  |
| keltner_breakout@v7 | anytime_long | 5Y | 17876 | -318.4 | -0.018 ±0.016 |  |
| keltner_breakout@v7 | anytime_long | 10Y | 33616 | -1618.2 | -0.048 ±0.012 |  |
| keltner_breakout@v7 | anytime_short | 5Y | 18352 | -1419.6 | -0.077 ±0.016 |  |
| keltner_breakout@v7 | anytime_short | 10Y | 34862 | -3972.1 | -0.114 ±0.011 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v7 | 5Y | 3571 (96 + 1156 unpaired) | +0.037 | -0.142 | -0.053 | -0.021 | 0.001 | beats the placebo |
| keltner_breakout@v7 | 10Y | 6651 (161 + 2178 unpaired) | +0.014 | -0.172 | -0.079 | -0.056 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v7 (timing) | 5Y | 3667 | 36228 | +0.040 | -0.048 | -0.047 | -0.011 | 0.001 | beats any moment |
| keltner_breakout@v7 (timing) | 10Y | 6812 | 68478 | +0.015 | -0.082 | -0.082 | -0.055 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v7 | base | BTCUSD | H1 | 5Y | 538 | +88.5 | +0.164 ±0.129 | 1.333 | 24.6 |  |
| keltner_breakout@v7 | base | BTCUSD | H1 | 10Y | 892 | +113.6 | +0.127 ±0.109 | 1.231 | 26.7 | ! |
| keltner_breakout@v7 | base | BTCUSD | H4 | 5Y | 160 | +45.0 | +0.281 ±0.257 | 1.554 | 8.2 |  |
| keltner_breakout@v7 | base | BTCUSD | H4 | 10Y | 292 | +76.5 | +0.262 ±0.195 | 1.489 | 10.0 | ! |
| keltner_breakout@v7 | base | XAUUSD | H1 | 5Y | 554 | -4.2 | -0.008 ±0.107 | 0.986 | 48.8 |  |
| keltner_breakout@v7 | base | XAUUSD | H1 | 10Y | 1049 | -7.6 | -0.007 ±0.079 | 0.987 | 54.8 |  |
| keltner_breakout@v7 | base | XAUUSD | H4 | 5Y | 174 | +2.0 | +0.011 ±0.172 | 1.024 | 20.2 |  |
| keltner_breakout@v7 | base | XAUUSD | H4 | 10Y | 322 | +5.6 | +0.017 ±0.127 | 1.035 | 21.0 |  |
| keltner_breakout@v7 | base | NAS100 | H1 | 5Y | 626 | +57.0 | +0.091 ±0.107 | 1.171 | 28.9 |  |
| keltner_breakout@v7 | base | NAS100 | H1 | 10Y | 1237 | -26.5 | -0.021 ±0.072 | 0.962 | 96.6 |  |
| keltner_breakout@v7 | base | NAS100 | H4 | 5Y | 212 | -17.8 | -0.084 ±0.132 | 0.828 | 22.9 |  |
| keltner_breakout@v7 | base | NAS100 | H4 | 10Y | 388 | -41.1 | -0.106 ±0.100 | 0.795 | 44.4 |  |
| keltner_breakout@v7 | base | XTIUSD | H1 | 5Y | 563 | -57.6 | -0.102 ±0.097 | 0.817 | 62.4 |  |
| keltner_breakout@v7 | base | XTIUSD | H1 | 10Y | 972 | -86.5 | -0.089 ±0.077 | 0.845 | 97.5 | ! |
| keltner_breakout@v7 | base | XTIUSD | H4 | 5Y | 149 | -26.8 | -0.180 ±0.182 | 0.686 | 38.8 |  |
| keltner_breakout@v7 | base | XTIUSD | H4 | 10Y | 283 | -18.3 | -0.065 ±0.132 | 0.878 | 41.4 | ! |
| keltner_breakout@v7 | base | GER40 | H1 | 5Y | 519 | +65.0 | +0.125 ±0.134 | 1.235 | 16.3 |  |
| keltner_breakout@v7 | base | GER40 | H1 | 10Y | 1046 | +77.1 | +0.074 ±0.089 | 1.13 | 34.0 |  |
| keltner_breakout@v7 | base | GER40 | H4 | 5Y | 172 | -4.2 | -0.024 ±0.162 | 0.953 | 22.8 |  |
| keltner_breakout@v7 | base | GER40 | H4 | 10Y | 331 | +10.9 | +0.033 ±0.136 | 1.064 | 27.8 |  |
| keltner_breakout@v7 | flip | BTCUSD | H1 | 5Y | 725 | -146.8 | -0.202 ±0.069 | 0.676 | 147.8 |  |
| keltner_breakout@v7 | flip | BTCUSD | H1 | 10Y | 1240 | -389.7 | -0.314 ±0.051 | 0.537 | 389.7 | ! |
| keltner_breakout@v7 | flip | BTCUSD | H4 | 5Y | 204 | -21.6 | -0.106 ±0.130 | 0.811 | 27.5 |  |
| keltner_breakout@v7 | flip | BTCUSD | H4 | 10Y | 372 | -92.4 | -0.248 ±0.095 | 0.602 | 98.3 | ! |
| keltner_breakout@v7 | flip | XAUUSD | H1 | 5Y | 717 | -71.7 | -0.100 ±0.073 | 0.832 | 81.4 |  |
| keltner_breakout@v7 | flip | XAUUSD | H1 | 10Y | 1385 | -189.0 | -0.136 ±0.052 | 0.776 | 193.3 |  |
| keltner_breakout@v7 | flip | XAUUSD | H4 | 5Y | 212 | -16.9 | -0.080 ±0.126 | 0.849 | 17.8 |  |
| keltner_breakout@v7 | flip | XAUUSD | H4 | 10Y | 391 | -51.2 | -0.131 ±0.090 | 0.762 | 53.0 |  |
| keltner_breakout@v7 | flip | NAS100 | H1 | 5Y | 831 | -65.2 | -0.078 ±0.072 | 0.869 | 77.8 |  |
| keltner_breakout@v7 | flip | NAS100 | H1 | 10Y | 1603 | -170.6 | -0.106 ±0.050 | 0.824 | 181.7 |  |
| keltner_breakout@v7 | flip | NAS100 | H4 | 5Y | 239 | +12.3 | +0.051 ±0.130 | 1.106 | 13.5 |  |
| keltner_breakout@v7 | flip | NAS100 | H4 | 10Y | 462 | -24.1 | -0.052 ±0.093 | 0.902 | 55.4 |  |
| keltner_breakout@v7 | flip | XTIUSD | H1 | 5Y | 735 | -93.4 | -0.127 ±0.072 | 0.789 | 97.3 |  |
| keltner_breakout@v7 | flip | XTIUSD | H1 | 10Y | 1267 | -187.0 | -0.148 ±0.054 | 0.76 | 190.8 | ! |
| keltner_breakout@v7 | flip | XTIUSD | H4 | 5Y | 173 | -13.4 | -0.077 ±0.132 | 0.85 | 27.2 |  |
| keltner_breakout@v7 | flip | XTIUSD | H4 | 10Y | 340 | -40.4 | -0.119 ±0.094 | 0.779 | 43.1 | ! |
| keltner_breakout@v7 | flip | GER40 | H1 | 5Y | 689 | -140.7 | -0.204 ±0.072 | 0.681 | 143.3 |  |
| keltner_breakout@v7 | flip | GER40 | H1 | 10Y | 1374 | -174.5 | -0.127 ±0.054 | 0.795 | 188.3 |  |
| keltner_breakout@v7 | flip | GER40 | H4 | 5Y | 202 | -0.8 | -0.004 ±0.122 | 0.991 | 27.0 |  |
| keltner_breakout@v7 | flip | GER40 | H4 | 10Y | 395 | -17.6 | -0.045 ±0.090 | 0.912 | 27.0 |  |
| keltner_breakout@v7 | anytime_long | BTCUSD | H1 | 5Y | 2415 | -100.9 | -0.042 ±0.044 | 0.904 | 111.8 |  |
| keltner_breakout@v7 | anytime_long | BTCUSD | H1 | 10Y | 4143 | -436.6 | -0.105 ±0.035 | 0.781 | 437.1 | ! |
| keltner_breakout@v7 | anytime_long | BTCUSD | H4 | 5Y | 1288 | -46.9 | -0.036 ±0.057 | 0.911 | 71.2 |  |
| keltner_breakout@v7 | anytime_long | BTCUSD | H4 | 10Y | 2151 | -218.9 | -0.102 ±0.045 | 0.783 | 241.9 | ! |
| keltner_breakout@v7 | anytime_long | XAUUSD | H1 | 5Y | 2343 | +28.9 | +0.012 ±0.047 | 1.029 | 123.2 |  |
| keltner_breakout@v7 | anytime_long | XAUUSD | H1 | 10Y | 4700 | -105.5 | -0.022 ±0.033 | 0.949 | 248.2 |  |
| keltner_breakout@v7 | anytime_long | XAUUSD | H4 | 5Y | 1219 | +51.8 | +0.042 ±0.055 | 1.115 | 60.4 |  |
| keltner_breakout@v7 | anytime_long | XAUUSD | H4 | 10Y | 2434 | -26.5 | -0.011 ±0.038 | 0.972 | 130.2 |  |
| keltner_breakout@v7 | anytime_long | NAS100 | H1 | 5Y | 2320 | +4.7 | +0.002 ±0.048 | 1.004 | 69.9 |  |
| keltner_breakout@v7 | anytime_long | NAS100 | H1 | 10Y | 4604 | -188.9 | -0.041 ±0.032 | 0.91 | 245.5 |  |
| keltner_breakout@v7 | anytime_long | NAS100 | H4 | 5Y | 1161 | +21.6 | +0.019 ±0.057 | 1.044 | 37.8 |  |
| keltner_breakout@v7 | anytime_long | NAS100 | H4 | 10Y | 2330 | -49.0 | -0.021 ±0.039 | 0.951 | 90.9 |  |
| keltner_breakout@v7 | anytime_long | XTIUSD | H1 | 5Y | 2365 | -142.7 | -0.060 ±0.043 | 0.871 | 181.2 |  |
| keltner_breakout@v7 | anytime_long | XTIUSD | H1 | 10Y | 4088 | -279.7 | -0.068 ±0.033 | 0.851 | 320.6 | ! |
| keltner_breakout@v7 | anytime_long | XTIUSD | H4 | 5Y | 1229 | -33.3 | -0.027 ±0.052 | 0.934 | 73.1 |  |
| keltner_breakout@v7 | anytime_long | XTIUSD | H4 | 10Y | 2135 | -73.0 | -0.034 ±0.039 | 0.917 | 111.8 | ! |
| keltner_breakout@v7 | anytime_long | GER40 | H1 | 5Y | 2271 | -89.3 | -0.039 ±0.050 | 0.917 | 127.5 |  |
| keltner_breakout@v7 | anytime_long | GER40 | H1 | 10Y | 4546 | -195.5 | -0.043 ±0.034 | 0.908 | 237.7 |  |
| keltner_breakout@v7 | anytime_long | GER40 | H4 | 5Y | 1265 | -12.2 | -0.010 ±0.053 | 0.976 | 52.3 |  |
| keltner_breakout@v7 | anytime_long | GER40 | H4 | 10Y | 2485 | -44.5 | -0.018 ±0.039 | 0.956 | 83.5 |  |
| keltner_breakout@v7 | anytime_short | BTCUSD | H1 | 5Y | 2425 | -106.4 | -0.044 ±0.046 | 0.901 | 169.1 |  |
| keltner_breakout@v7 | anytime_short | BTCUSD | H1 | 10Y | 4250 | -625.0 | -0.147 ±0.035 | 0.711 | 647.1 | ! |
| keltner_breakout@v7 | anytime_short | BTCUSD | H4 | 5Y | 1291 | -56.5 | -0.044 ±0.053 | 0.893 | 100.2 |  |
| keltner_breakout@v7 | anytime_short | BTCUSD | H4 | 10Y | 2216 | -351.8 | -0.159 ±0.042 | 0.681 | 368.5 | ! |
| keltner_breakout@v7 | anytime_short | XAUUSD | H1 | 5Y | 2417 | -250.6 | -0.104 ±0.044 | 0.78 | 273.1 |  |
| keltner_breakout@v7 | anytime_short | XAUUSD | H1 | 10Y | 4787 | -478.6 | -0.100 ±0.031 | 0.786 | 509.6 |  |
| keltner_breakout@v7 | anytime_short | XAUUSD | H4 | 5Y | 1305 | -137.5 | -0.105 ±0.050 | 0.755 | 147.3 |  |
| keltner_breakout@v7 | anytime_short | XAUUSD | H4 | 10Y | 2586 | -268.5 | -0.104 ±0.035 | 0.758 | 279.8 |  |
| keltner_breakout@v7 | anytime_short | NAS100 | H1 | 5Y | 2390 | -172.5 | -0.072 ±0.047 | 0.848 | 196.5 |  |
| keltner_breakout@v7 | anytime_short | NAS100 | H1 | 10Y | 4847 | -649.0 | -0.134 ±0.032 | 0.737 | 671.9 |  |
| keltner_breakout@v7 | anytime_short | NAS100 | H4 | 5Y | 1214 | -85.8 | -0.071 ±0.057 | 0.843 | 97.1 |  |
| keltner_breakout@v7 | anytime_short | NAS100 | H4 | 10Y | 2534 | -320.7 | -0.127 ±0.037 | 0.73 | 335.2 |  |
| keltner_breakout@v7 | anytime_short | XTIUSD | H1 | 5Y | 2390 | -217.8 | -0.091 ±0.045 | 0.813 | 222.4 |  |
| keltner_breakout@v7 | anytime_short | XTIUSD | H1 | 10Y | 4172 | -462.2 | -0.111 ±0.034 | 0.774 | 472.9 | ! |
| keltner_breakout@v7 | anytime_short | XTIUSD | H4 | 5Y | 1260 | -112.3 | -0.089 ±0.050 | 0.794 | 115.7 |  |
| keltner_breakout@v7 | anytime_short | XTIUSD | H4 | 10Y | 2185 | -222.7 | -0.102 ±0.040 | 0.771 | 227.3 | ! |
| keltner_breakout@v7 | anytime_short | GER40 | H1 | 5Y | 2360 | -183.4 | -0.078 ±0.049 | 0.841 | 207.6 |  |
| keltner_breakout@v7 | anytime_short | GER40 | H1 | 10Y | 4722 | -392.0 | -0.083 ±0.034 | 0.833 | 418.2 |  |
| keltner_breakout@v7 | anytime_short | GER40 | H4 | 5Y | 1300 | -96.7 | -0.074 ±0.050 | 0.818 | 113.0 |  |
| keltner_breakout@v7 | anytime_short | GER40 | H4 | 10Y | 2563 | -201.6 | -0.079 ±0.036 | 0.811 | 214.6 |  |

Data warnings:
- keltner_breakout@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|anytime_long|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|anytime_long|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|anytime_short|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|anytime_short|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
