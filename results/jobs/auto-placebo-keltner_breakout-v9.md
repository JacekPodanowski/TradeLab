# JOB auto-placebo-keltner_breakout-v9 | placebo | keltner_breakout@v9 | 2026-10-17 01:08 UTC | 60 runs in 499s
Q: Does keltner_breakout@v9's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 1212 | +181.7 | +0.150 ±0.082 | screen ✓ |
| keltner_breakout@v9 | base | 10Y | 2205 | +268.7 | +0.122 ±0.059 | screen ✓ |
| keltner_breakout@v9 | flip | 5Y | 1624 | -182.1 | -0.112 ±0.050 |  |
| keltner_breakout@v9 | flip | 10Y | 2960 | -448.2 | -0.151 ±0.036 |  |
| keltner_breakout@v9 | anytime | 5Y | 10972 | -56.6 | -0.005 ±0.021 |  |
| keltner_breakout@v9 | anytime | 10Y | 21184 | -737.5 | -0.035 ±0.015 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | 5Y | 1188 (24 + 436 unpaired) | +0.138 | -0.131 | +0.004 | +0.061 | 0.001 | beats the placebo |
| keltner_breakout@v9 | 10Y | 2169 (36 + 791 unpaired) | +0.119 | -0.171 | -0.026 | +0.019 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 (timing) | 5Y | 1212 | 10972 | +0.150 | -0.005 | -0.006 | +0.056 | 0.001 | beats any moment |
| keltner_breakout@v9 (timing) | 10Y | 2205 | 21184 | +0.122 | -0.035 | -0.036 | +0.009 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | BTCUSD | H1 | 5Y | 172 | +30.6 | +0.178 ±0.256 | 1.357 | 14.8 |  |
| keltner_breakout@v9 | base | BTCUSD | H1 | 10Y | 287 | +60.5 | +0.211 ±0.201 | 1.409 | 14.8 | ! |
| keltner_breakout@v9 | base | BTCUSD | H4 | 5Y | 50 | +33.6 | +0.671 ±0.552 | 2.259 | 3.6 | n<100 |
| keltner_breakout@v9 | base | BTCUSD | H4 | 10Y | 104 | +52.1 | +0.501 ±0.346 | 1.968 | 5.4 | ! |
| keltner_breakout@v9 | base | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v9 | base | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 5Y | 241 | +46.5 | +0.193 ±0.191 | 1.37 | 22.6 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 10Y | 469 | +43.8 | +0.093 ±0.123 | 1.179 | 27.5 |  |
| keltner_breakout@v9 | base | NAS100 | H4 | 5Y | 84 | +9.2 | +0.110 ±0.211 | 1.271 | 9.8 | n<100 |
| keltner_breakout@v9 | base | NAS100 | H4 | 10Y | 154 | +8.6 | +0.056 ±0.154 | 1.128 | 9.8 |  |
| keltner_breakout@v9 | base | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H1 | 10Y | 187 | -27.6 | -0.148 ±0.153 | 0.739 | 34.1 | ! |
| keltner_breakout@v9 | base | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H4 | 10Y | 58 | -1.0 | -0.018 ±0.361 | 0.966 | 16.0 | n<100 ! |
| keltner_breakout@v9 | base | GER40 | H1 | 5Y | 162 | +38.3 | +0.236 ±0.251 | 1.462 | 14.5 |  |
| keltner_breakout@v9 | base | GER40 | H1 | 10Y | 320 | +55.4 | +0.173 ±0.163 | 1.331 | 14.5 |  |
| keltner_breakout@v9 | base | GER40 | H4 | 5Y | 59 | +11.7 | +0.199 ±0.315 | 1.415 | 7.8 | n<100 |
| keltner_breakout@v9 | base | GER40 | H4 | 10Y | 107 | +16.6 | +0.155 ±0.219 | 1.331 | 7.8 |  |
| keltner_breakout@v9 | flip | BTCUSD | H1 | 5Y | 225 | -23.2 | -0.103 ±0.134 | 0.832 | 39.7 |  |
| keltner_breakout@v9 | flip | BTCUSD | H1 | 10Y | 394 | -94.9 | -0.241 ±0.095 | 0.636 | 103.1 | ! |
| keltner_breakout@v9 | flip | BTCUSD | H4 | 5Y | 67 | -5.0 | -0.075 ±0.247 | 0.874 | 15.4 | n<100 |
| keltner_breakout@v9 | flip | BTCUSD | H4 | 10Y | 135 | -29.2 | -0.216 ±0.162 | 0.654 | 34.6 | ! |
| keltner_breakout@v9 | flip | XAUUSD | H1 | 5Y | 333 | -26.9 | -0.081 ±0.111 | 0.865 | 51.9 |  |
| keltner_breakout@v9 | flip | XAUUSD | H1 | 10Y | 537 | -73.9 | -0.138 ±0.086 | 0.778 | 74.5 |  |
| keltner_breakout@v9 | flip | XAUUSD | H4 | 5Y | 115 | -21.8 | -0.189 ±0.172 | 0.676 | 25.0 |  |
| keltner_breakout@v9 | flip | XAUUSD | H4 | 10Y | 176 | -33.5 | -0.191 ±0.140 | 0.681 | 36.3 |  |
| keltner_breakout@v9 | flip | NAS100 | H1 | 5Y | 346 | -33.9 | -0.098 ±0.117 | 0.84 | 54.3 |  |
| keltner_breakout@v9 | flip | NAS100 | H1 | 10Y | 645 | -89.1 | -0.138 ±0.083 | 0.781 | 108.6 |  |
| keltner_breakout@v9 | flip | NAS100 | H4 | 5Y | 94 | -3.6 | -0.038 ±0.214 | 0.926 | 19.2 | n<100 |
| keltner_breakout@v9 | flip | NAS100 | H4 | 10Y | 187 | -29.9 | -0.160 ±0.135 | 0.711 | 43.4 |  |
| keltner_breakout@v9 | flip | XTIUSD | H1 | 5Y | 111 | +4.3 | +0.039 ±0.205 | 1.068 | 8.2 |  |
| keltner_breakout@v9 | flip | XTIUSD | H1 | 10Y | 246 | -16.7 | -0.068 ±0.126 | 0.884 | 33.6 | ! |
| keltner_breakout@v9 | flip | XTIUSD | H4 | 5Y | 29 | -6.2 | -0.214 ±0.312 | 0.622 | 9.6 | n<100 |
| keltner_breakout@v9 | flip | XTIUSD | H4 | 10Y | 75 | -14.1 | -0.187 ±0.194 | 0.668 | 14.8 | n<100 ! |
| keltner_breakout@v9 | flip | GER40 | H1 | 5Y | 227 | -54.5 | -0.240 ±0.126 | 0.633 | 59.2 |  |
| keltner_breakout@v9 | flip | GER40 | H1 | 10Y | 435 | -54.9 | -0.126 ±0.097 | 0.796 | 68.2 |  |
| keltner_breakout@v9 | flip | GER40 | H4 | 5Y | 77 | -11.3 | -0.147 ±0.176 | 0.699 | 16.4 | n<100 |
| keltner_breakout@v9 | flip | GER40 | H4 | 10Y | 130 | -12.0 | -0.093 ±0.150 | 0.816 | 17.1 |  |
| keltner_breakout@v9 | anytime | BTCUSD | H1 | 5Y | 1406 | -56.7 | -0.040 ±0.057 | 0.906 | 61.4 |  |
| keltner_breakout@v9 | anytime | BTCUSD | H1 | 10Y | 2624 | -190.5 | -0.073 ±0.044 | 0.843 | 205.7 | ! |
| keltner_breakout@v9 | anytime | BTCUSD | H4 | 5Y | 759 | -6.3 | -0.008 ±0.079 | 0.979 | 35.0 |  |
| keltner_breakout@v9 | anytime | BTCUSD | H4 | 10Y | 1383 | -72.8 | -0.053 ±0.057 | 0.88 | 104.5 | ! |
| keltner_breakout@v9 | anytime | XAUUSD | H1 | 5Y | 1783 | +45.9 | +0.026 ±0.055 | 1.06 | 106.2 |  |
| keltner_breakout@v9 | anytime | XAUUSD | H1 | 10Y | 3101 | +14.2 | +0.005 ±0.041 | 1.011 | 131.2 |  |
| keltner_breakout@v9 | anytime | XAUUSD | H4 | 5Y | 933 | +47.3 | +0.051 ±0.065 | 1.135 | 64.9 |  |
| keltner_breakout@v9 | anytime | XAUUSD | H4 | 10Y | 1612 | +22.8 | +0.014 ±0.049 | 1.037 | 80.4 |  |
| keltner_breakout@v9 | anytime | NAS100 | H1 | 5Y | 1853 | +30.6 | +0.017 ±0.054 | 1.038 | 41.0 |  |
| keltner_breakout@v9 | anytime | NAS100 | H1 | 10Y | 3620 | -93.5 | -0.026 ±0.037 | 0.943 | 151.2 |  |
| keltner_breakout@v9 | anytime | NAS100 | H4 | 5Y | 917 | +25.7 | +0.028 ±0.065 | 1.067 | 24.9 |  |
| keltner_breakout@v9 | anytime | NAS100 | H4 | 10Y | 1806 | -5.9 | -0.003 ±0.045 | 0.992 | 46.8 |  |
| keltner_breakout@v9 | anytime | XTIUSD | H1 | 5Y | 734 | -78.0 | -0.106 ±0.077 | 0.782 | 100.8 |  |
| keltner_breakout@v9 | anytime | XTIUSD | H1 | 10Y | 1562 | -134.2 | -0.086 ±0.053 | 0.818 | 154.3 | ! |
| keltner_breakout@v9 | anytime | XTIUSD | H4 | 5Y | 396 | -36.8 | -0.093 ±0.082 | 0.786 | 48.8 |  |
| keltner_breakout@v9 | anytime | XTIUSD | H4 | 10Y | 830 | -51.2 | -0.062 ±0.059 | 0.853 | 60.6 | ! |
| keltner_breakout@v9 | anytime | GER40 | H1 | 5Y | 1413 | -31.1 | -0.022 ±0.068 | 0.954 | 61.7 |  |
| keltner_breakout@v9 | anytime | GER40 | H1 | 10Y | 2987 | -180.9 | -0.061 ±0.043 | 0.873 | 234.6 |  |
| keltner_breakout@v9 | anytime | GER40 | H4 | 5Y | 778 | +2.8 | +0.004 ±0.070 | 1.009 | 30.1 |  |
| keltner_breakout@v9 | anytime | GER40 | H4 | 10Y | 1659 | -45.3 | -0.027 ±0.046 | 0.933 | 90.6 |  |

Data warnings:
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
