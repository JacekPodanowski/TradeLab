# JOB auto-placebo-keltner_breakout-v2 | placebo | keltner_breakout@v2 | 2026-10-13 00:43 UTC | 60 runs in 146s
Q: Does keltner_breakout@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v2 | base | 5Y | 1464 | +47.6 | +0.033 ±0.048 | screen ✓ |
| keltner_breakout@v2 | base | 10Y | 2927 | +65.0 | +0.022 ±0.035 | screen ✓ |
| keltner_breakout@v2 | flip | 5Y | 1793 | -138.8 | -0.077 ±0.033 |  |
| keltner_breakout@v2 | flip | 10Y | 3640 | -389.8 | -0.107 ±0.023 |  |
| keltner_breakout@v2 | anytime | 5Y | 16673 | -237.1 | -0.014 ±0.011 |  |
| keltner_breakout@v2 | anytime | 10Y | 31401 | -1079.2 | -0.034 ±0.008 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v2 | 5Y | 1450 (14 + 343 unpaired) | +0.035 | -0.077 | -0.021 | +0.017 | 0.007 | beats the placebo |
| keltner_breakout@v2 | 10Y | 2903 (24 + 737 unpaired) | +0.024 | -0.115 | -0.046 | -0.018 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v2 (timing) | 5Y | 1464 | 16673 | +0.033 | -0.014 | -0.012 | +0.027 | 0.036 | beats any moment |
| keltner_breakout@v2 (timing) | 10Y | 2927 | 31401 | +0.022 | -0.034 | -0.034 | -0.007 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v2 | base | BTCUSD | H1 | 5Y | 190 | +0.7 | +0.004 ±0.155 | 1.009 | 8.9 |  |
| keltner_breakout@v2 | base | BTCUSD | H1 | 10Y | 330 | +29.1 | +0.088 ±0.137 | 1.208 | 11.7 | ! |
| keltner_breakout@v2 | base | BTCUSD | H4 | 5Y | 61 | +6.3 | +0.104 ±0.260 | 1.278 | 5.5 | n<100 |
| keltner_breakout@v2 | base | BTCUSD | H4 | 10Y | 133 | +28.2 | +0.212 ±0.205 | 1.546 | 5.5 | ! |
| keltner_breakout@v2 | base | XAUUSD | H1 | 5Y | 249 | +6.3 | +0.025 ±0.120 | 1.058 | 29.0 |  |
| keltner_breakout@v2 | base | XAUUSD | H1 | 10Y | 457 | +22.8 | +0.050 ±0.090 | 1.123 | 29.0 |  |
| keltner_breakout@v2 | base | XAUUSD | H4 | 5Y | 93 | +11.9 | +0.128 ±0.161 | 1.422 | 7.7 | n<100 |
| keltner_breakout@v2 | base | XAUUSD | H4 | 10Y | 179 | +13.0 | +0.072 ±0.125 | 1.222 | 10.2 |  |
| keltner_breakout@v2 | base | NAS100 | H1 | 5Y | 254 | +17.1 | +0.067 ±0.121 | 1.176 | 14.0 |  |
| keltner_breakout@v2 | base | NAS100 | H1 | 10Y | 550 | -19.5 | -0.036 ±0.073 | 0.912 | 41.5 |  |
| keltner_breakout@v2 | base | NAS100 | H4 | 5Y | 112 | +5.7 | +0.051 ±0.130 | 1.173 | 6.5 |  |
| keltner_breakout@v2 | base | NAS100 | H4 | 10Y | 238 | -11.5 | -0.048 ±0.085 | 0.857 | 20.8 |  |
| keltner_breakout@v2 | base | XTIUSD | H1 | 5Y | 185 | -22.0 | -0.119 ±0.121 | 0.731 | 23.2 |  |
| keltner_breakout@v2 | base | XTIUSD | H1 | 10Y | 358 | -17.3 | -0.048 ±0.092 | 0.884 | 33.0 | ! |
| keltner_breakout@v2 | base | XTIUSD | H4 | 5Y | 63 | +2.6 | +0.042 ±0.239 | 1.122 | 7.8 | n<100 |
| keltner_breakout@v2 | base | XTIUSD | H4 | 10Y | 143 | -7.1 | -0.050 ±0.130 | 0.861 | 17.0 | ! |
| keltner_breakout@v2 | base | GER40 | H1 | 5Y | 188 | +13.3 | +0.071 ±0.142 | 1.196 | 9.2 |  |
| keltner_breakout@v2 | base | GER40 | H1 | 10Y | 398 | +11.4 | +0.029 ±0.095 | 1.072 | 18.2 |  |
| keltner_breakout@v2 | base | GER40 | H4 | 5Y | 69 | +5.7 | +0.083 ±0.208 | 1.219 | 6.4 | n<100 |
| keltner_breakout@v2 | base | GER40 | H4 | 10Y | 141 | +16.0 | +0.114 ±0.144 | 1.324 | 8.2 |  |
| keltner_breakout@v2 | flip | BTCUSD | H1 | 5Y | 238 | -1.7 | -0.007 ±0.093 | 0.982 | 8.6 |  |
| keltner_breakout@v2 | flip | BTCUSD | H1 | 10Y | 454 | -68.0 | -0.150 ±0.068 | 0.68 | 70.9 | ! |
| keltner_breakout@v2 | flip | BTCUSD | H4 | 5Y | 68 | -0.8 | -0.011 ±0.166 | 0.969 | 8.4 | n<100 |
| keltner_breakout@v2 | flip | BTCUSD | H4 | 10Y | 164 | -32.7 | -0.199 ±0.108 | 0.574 | 37.7 | ! |
| keltner_breakout@v2 | flip | XAUUSD | H1 | 5Y | 327 | -22.0 | -0.067 ±0.081 | 0.846 | 32.4 |  |
| keltner_breakout@v2 | flip | XAUUSD | H1 | 10Y | 596 | -67.2 | -0.113 ±0.059 | 0.753 | 67.2 |  |
| keltner_breakout@v2 | flip | XAUUSD | H4 | 5Y | 112 | -26.5 | -0.237 ±0.122 | 0.505 | 27.7 |  |
| keltner_breakout@v2 | flip | XAUUSD | H4 | 10Y | 205 | -34.9 | -0.170 ±0.093 | 0.614 | 35.5 |  |
| keltner_breakout@v2 | flip | NAS100 | H1 | 5Y | 322 | -26.3 | -0.082 ±0.083 | 0.813 | 44.7 |  |
| keltner_breakout@v2 | flip | NAS100 | H1 | 10Y | 689 | -66.3 | -0.096 ±0.057 | 0.783 | 78.4 |  |
| keltner_breakout@v2 | flip | NAS100 | H4 | 5Y | 125 | -13.2 | -0.106 ±0.118 | 0.729 | 21.5 |  |
| keltner_breakout@v2 | flip | NAS100 | H4 | 10Y | 263 | -18.3 | -0.070 ±0.081 | 0.808 | 25.8 |  |
| keltner_breakout@v2 | flip | XTIUSD | H1 | 5Y | 217 | +7.2 | +0.033 ±0.091 | 1.099 | 8.5 |  |
| keltner_breakout@v2 | flip | XTIUSD | H1 | 10Y | 445 | -29.6 | -0.067 ±0.065 | 0.836 | 43.9 | ! |
| keltner_breakout@v2 | flip | XTIUSD | H4 | 5Y | 68 | -1.2 | -0.017 ±0.156 | 0.948 | 7.3 | n<100 |
| keltner_breakout@v2 | flip | XTIUSD | H4 | 10Y | 155 | -0.3 | -0.002 ±0.097 | 0.993 | 7.3 | ! |
| keltner_breakout@v2 | flip | GER40 | H1 | 5Y | 237 | -48.4 | -0.204 ±0.089 | 0.577 | 50.2 |  |
| keltner_breakout@v2 | flip | GER40 | H1 | 10Y | 506 | -57.4 | -0.113 ±0.062 | 0.739 | 59.3 |  |
| keltner_breakout@v2 | flip | GER40 | H4 | 5Y | 79 | -6.0 | -0.076 ±0.154 | 0.81 | 11.5 | n<100 |
| keltner_breakout@v2 | flip | GER40 | H4 | 10Y | 163 | -15.0 | -0.092 ±0.107 | 0.772 | 17.6 |  |
| keltner_breakout@v2 | anytime | BTCUSD | H1 | 5Y | 2327 | -86.3 | -0.037 ±0.033 | 0.879 | 92.9 |  |
| keltner_breakout@v2 | anytime | BTCUSD | H1 | 10Y | 3991 | -312.5 | -0.078 ±0.026 | 0.771 | 314.0 | ! |
| keltner_breakout@v2 | anytime | BTCUSD | H4 | 5Y | 1130 | -30.8 | -0.027 ±0.041 | 0.9 | 38.0 |  |
| keltner_breakout@v2 | anytime | BTCUSD | H4 | 10Y | 1886 | -137.0 | -0.073 ±0.033 | 0.773 | 143.8 | ! |
| keltner_breakout@v2 | anytime | XAUUSD | H1 | 5Y | 2265 | +34.6 | +0.015 ±0.032 | 1.052 | 71.1 |  |
| keltner_breakout@v2 | anytime | XAUUSD | H1 | 10Y | 4531 | -42.8 | -0.009 ±0.023 | 0.968 | 148.6 |  |
| keltner_breakout@v2 | anytime | XAUUSD | H4 | 5Y | 1074 | +41.2 | +0.038 ±0.038 | 1.17 | 28.7 |  |
| keltner_breakout@v2 | anytime | XAUUSD | H4 | 10Y | 2154 | -11.9 | -0.006 ±0.026 | 0.977 | 76.0 |  |
| keltner_breakout@v2 | anytime | NAS100 | H1 | 5Y | 2216 | -36.6 | -0.017 ±0.034 | 0.95 | 53.7 |  |
| keltner_breakout@v2 | anytime | NAS100 | H1 | 10Y | 4406 | -156.3 | -0.035 ±0.023 | 0.893 | 168.8 |  |
| keltner_breakout@v2 | anytime | NAS100 | H4 | 5Y | 1018 | -2.1 | -0.002 ±0.041 | 0.993 | 26.8 |  |
| keltner_breakout@v2 | anytime | NAS100 | H4 | 10Y | 2061 | -47.9 | -0.023 ±0.028 | 0.92 | 63.9 |  |
| keltner_breakout@v2 | anytime | XTIUSD | H1 | 5Y | 2258 | -64.5 | -0.029 ±0.031 | 0.91 | 94.2 |  |
| keltner_breakout@v2 | anytime | XTIUSD | H1 | 10Y | 3912 | -144.9 | -0.037 ±0.023 | 0.883 | 174.7 | ! |
| keltner_breakout@v2 | anytime | XTIUSD | H4 | 5Y | 1074 | -23.9 | -0.022 ±0.036 | 0.917 | 41.0 |  |
| keltner_breakout@v2 | anytime | XTIUSD | H4 | 10Y | 1870 | -50.4 | -0.027 ±0.028 | 0.9 | 71.0 | ! |
| keltner_breakout@v2 | anytime | GER40 | H1 | 5Y | 2191 | -46.4 | -0.021 ±0.034 | 0.935 | 87.5 |  |
| keltner_breakout@v2 | anytime | GER40 | H1 | 10Y | 4385 | -118.4 | -0.027 ±0.024 | 0.917 | 162.1 |  |
| keltner_breakout@v2 | anytime | GER40 | H4 | 5Y | 1120 | -22.4 | -0.020 ±0.037 | 0.926 | 41.5 |  |
| keltner_breakout@v2 | anytime | GER40 | H4 | 10Y | 2205 | -57.1 | -0.026 ±0.027 | 0.905 | 75.0 |  |

Data warnings:
- keltner_breakout@v2|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
