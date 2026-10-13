# JOB auto-placebo-keltner_breakout-v3 | placebo | keltner_breakout@v3 | 2026-10-13 00:44 UTC | 60 runs in 141s
Q: Does keltner_breakout@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base | 5Y | 2831 | +203.3 | +0.072 ±0.050 | screen ✓ |
| keltner_breakout@v3 | base | 10Y | 5209 | +257.2 | +0.049 ±0.037 | screen ✓ |
| keltner_breakout@v3 | flip | 5Y | 3687 | -423.1 | -0.115 ±0.031 |  |
| keltner_breakout@v3 | flip | 10Y | 6935 | -1005.9 | -0.145 ±0.023 |  |
| keltner_breakout@v3 | anytime | 5Y | 17855 | -360.3 | -0.020 ±0.016 |  |
| keltner_breakout@v3 | anytime | 10Y | 33574 | -1672.6 | -0.050 ±0.012 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 | 5Y | 2729 (102 + 958 unpaired) | +0.081 | -0.095 | -0.007 | +0.031 | 0.001 | beats the placebo |
| keltner_breakout@v3 | 10Y | 5046 (163 + 1889 unpaired) | +0.052 | -0.147 | -0.048 | -0.021 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 (timing) | 5Y | 2831 | 17855 | +0.072 | -0.020 | -0.021 | +0.014 | 0.001 | beats any moment |
| keltner_breakout@v3 (timing) | 10Y | 5209 | 33574 | +0.049 | -0.050 | -0.050 | -0.022 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base | BTCUSD | H1 | 5Y | 399 | +29.9 | +0.075 ±0.151 | 1.131 | 18.0 |  |
| keltner_breakout@v3 | base | BTCUSD | H1 | 10Y | 638 | +67.5 | +0.106 ±0.130 | 1.185 | 18.0 | ! |
| keltner_breakout@v3 | base | BTCUSD | H4 | 5Y | 117 | +42.9 | +0.367 ±0.348 | 1.692 | 8.6 |  |
| keltner_breakout@v3 | base | BTCUSD | H4 | 10Y | 221 | +76.9 | +0.348 ±0.243 | 1.649 | 9.3 | ! |
| keltner_breakout@v3 | base | XAUUSD | H1 | 5Y | 452 | +29.0 | +0.064 ±0.131 | 1.111 | 58.8 |  |
| keltner_breakout@v3 | base | XAUUSD | H1 | 10Y | 819 | +62.1 | +0.076 ±0.099 | 1.133 | 58.8 |  |
| keltner_breakout@v3 | base | XAUUSD | H4 | 5Y | 153 | +30.3 | +0.198 ±0.194 | 1.45 | 17.7 |  |
| keltner_breakout@v3 | base | XAUUSD | H4 | 10Y | 287 | +31.0 | +0.108 ±0.147 | 1.222 | 22.8 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 5Y | 446 | +37.9 | +0.085 ±0.127 | 1.157 | 37.9 |  |
| keltner_breakout@v3 | base | NAS100 | H1 | 10Y | 905 | -4.0 | -0.004 ±0.081 | 0.992 | 48.8 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 5Y | 168 | +20.0 | +0.119 ±0.154 | 1.289 | 15.1 |  |
| keltner_breakout@v3 | base | NAS100 | H4 | 10Y | 340 | -1.3 | -0.004 ±0.103 | 0.992 | 27.7 |  |
| keltner_breakout@v3 | base | XTIUSD | H1 | 5Y | 448 | -55.2 | -0.123 ±0.105 | 0.788 | 68.8 |  |
| keltner_breakout@v3 | base | XTIUSD | H1 | 10Y | 750 | -65.9 | -0.088 ±0.086 | 0.848 | 84.8 | ! |
| keltner_breakout@v3 | base | XTIUSD | H4 | 5Y | 135 | -8.7 | -0.065 ±0.211 | 0.88 | 24.3 |  |
| keltner_breakout@v3 | base | XTIUSD | H4 | 10Y | 241 | -16.2 | -0.067 ±0.144 | 0.875 | 34.1 | ! |
| keltner_breakout@v3 | base | GER40 | H1 | 5Y | 385 | +52.7 | +0.137 ±0.146 | 1.259 | 14.8 |  |
| keltner_breakout@v3 | base | GER40 | H1 | 10Y | 760 | +54.1 | +0.071 ±0.101 | 1.126 | 45.8 |  |
| keltner_breakout@v3 | base | GER40 | H4 | 5Y | 128 | +24.3 | +0.190 ±0.202 | 1.439 | 10.1 |  |
| keltner_breakout@v3 | base | GER40 | H4 | 10Y | 248 | +53.0 | +0.214 ±0.144 | 1.507 | 11.6 |  |
| keltner_breakout@v3 | flip | BTCUSD | H1 | 5Y | 531 | -31.9 | -0.060 ±0.085 | 0.896 | 49.3 |  |
| keltner_breakout@v3 | flip | BTCUSD | H1 | 10Y | 913 | -216.4 | -0.237 ±0.062 | 0.638 | 227.9 | ! |
| keltner_breakout@v3 | flip | BTCUSD | H4 | 5Y | 145 | -7.9 | -0.055 ±0.159 | 0.899 | 24.2 |  |
| keltner_breakout@v3 | flip | BTCUSD | H4 | 10Y | 291 | -62.0 | -0.213 ±0.104 | 0.641 | 74.1 | ! |
| keltner_breakout@v3 | flip | XAUUSD | H1 | 5Y | 600 | -48.9 | -0.081 ±0.080 | 0.861 | 56.3 |  |
| keltner_breakout@v3 | flip | XAUUSD | H1 | 10Y | 1125 | -137.5 | -0.122 ±0.057 | 0.797 | 137.5 |  |
| keltner_breakout@v3 | flip | XAUUSD | H4 | 5Y | 196 | -45.7 | -0.233 ±0.119 | 0.598 | 51.2 |  |
| keltner_breakout@v3 | flip | XAUUSD | H4 | 10Y | 354 | -56.8 | -0.161 ±0.094 | 0.711 | 58.5 |  |
| keltner_breakout@v3 | flip | NAS100 | H1 | 5Y | 581 | -75.4 | -0.130 ±0.084 | 0.788 | 85.9 |  |
| keltner_breakout@v3 | flip | NAS100 | H1 | 10Y | 1195 | -181.2 | -0.152 ±0.057 | 0.755 | 191.2 |  |
| keltner_breakout@v3 | flip | NAS100 | H4 | 5Y | 195 | -25.8 | -0.132 ±0.131 | 0.757 | 34.3 |  |
| keltner_breakout@v3 | flip | NAS100 | H4 | 10Y | 398 | -24.9 | -0.062 ±0.099 | 0.878 | 47.1 |  |
| keltner_breakout@v3 | flip | XTIUSD | H1 | 5Y | 591 | -47.3 | -0.080 ±0.078 | 0.859 | 64.5 |  |
| keltner_breakout@v3 | flip | XTIUSD | H1 | 10Y | 1014 | -128.2 | -0.126 ±0.059 | 0.785 | 148.3 | ! |
| keltner_breakout@v3 | flip | XTIUSD | H4 | 5Y | 152 | -9.1 | -0.060 ±0.147 | 0.882 | 17.6 |  |
| keltner_breakout@v3 | flip | XTIUSD | H4 | 10Y | 280 | -27.0 | -0.096 ±0.105 | 0.814 | 30.0 | ! |
| keltner_breakout@v3 | flip | GER40 | H1 | 5Y | 544 | -126.1 | -0.232 ±0.079 | 0.637 | 126.3 |  |
| keltner_breakout@v3 | flip | GER40 | H1 | 10Y | 1063 | -144.7 | -0.136 ±0.059 | 0.776 | 153.2 |  |
| keltner_breakout@v3 | flip | GER40 | H4 | 5Y | 152 | -5.0 | -0.033 ±0.139 | 0.93 | 19.8 |  |
| keltner_breakout@v3 | flip | GER40 | H4 | 10Y | 302 | -27.1 | -0.090 ±0.105 | 0.826 | 32.9 |  |
| keltner_breakout@v3 | anytime | BTCUSD | H1 | 5Y | 2412 | -108.5 | -0.045 ±0.044 | 0.899 | 118.5 |  |
| keltner_breakout@v3 | anytime | BTCUSD | H1 | 10Y | 4136 | -442.5 | -0.107 ±0.035 | 0.78 | 443.7 | ! |
| keltner_breakout@v3 | anytime | BTCUSD | H4 | 5Y | 1284 | -48.8 | -0.038 ±0.057 | 0.908 | 71.7 |  |
| keltner_breakout@v3 | anytime | BTCUSD | H4 | 10Y | 2145 | -221.4 | -0.103 ±0.045 | 0.782 | 242.9 | ! |
| keltner_breakout@v3 | anytime | XAUUSD | H1 | 5Y | 2342 | +23.9 | +0.010 ±0.047 | 1.024 | 124.8 |  |
| keltner_breakout@v3 | anytime | XAUUSD | H1 | 10Y | 4697 | -111.0 | -0.024 ±0.033 | 0.947 | 252.0 |  |
| keltner_breakout@v3 | anytime | XAUUSD | H4 | 5Y | 1217 | +47.7 | +0.039 ±0.056 | 1.105 | 63.9 |  |
| keltner_breakout@v3 | anytime | XAUUSD | H4 | 10Y | 2431 | -30.4 | -0.013 ±0.038 | 0.968 | 133.2 |  |
| keltner_breakout@v3 | anytime | NAS100 | H1 | 5Y | 2319 | -4.3 | -0.002 ±0.048 | 0.996 | 68.2 |  |
| keltner_breakout@v3 | anytime | NAS100 | H1 | 10Y | 4602 | -210.0 | -0.046 ±0.032 | 0.902 | 257.6 |  |
| keltner_breakout@v3 | anytime | NAS100 | H4 | 5Y | 1157 | +17.5 | +0.015 ±0.058 | 1.035 | 37.5 |  |
| keltner_breakout@v3 | anytime | NAS100 | H4 | 10Y | 2325 | -61.3 | -0.026 ±0.039 | 0.94 | 99.4 |  |
| keltner_breakout@v3 | anytime | XTIUSD | H1 | 5Y | 2363 | -149.0 | -0.063 ±0.043 | 0.867 | 186.3 |  |
| keltner_breakout@v3 | anytime | XTIUSD | H1 | 10Y | 4082 | -282.6 | -0.069 ±0.033 | 0.852 | 322.2 | ! |
| keltner_breakout@v3 | anytime | XTIUSD | H4 | 5Y | 1228 | -34.9 | -0.028 ±0.053 | 0.931 | 76.2 |  |
| keltner_breakout@v3 | anytime | XTIUSD | H4 | 10Y | 2134 | -75.3 | -0.035 ±0.039 | 0.915 | 115.4 | ! |
| keltner_breakout@v3 | anytime | GER40 | H1 | 5Y | 2269 | -87.5 | -0.039 ±0.050 | 0.92 | 130.6 |  |
| keltner_breakout@v3 | anytime | GER40 | H1 | 10Y | 4542 | -187.5 | -0.041 ±0.035 | 0.913 | 237.9 |  |
| keltner_breakout@v3 | anytime | GER40 | H4 | 5Y | 1264 | -16.4 | -0.013 ±0.053 | 0.968 | 53.8 |  |
| keltner_breakout@v3 | anytime | GER40 | H4 | 10Y | 2480 | -50.7 | -0.020 ±0.039 | 0.95 | 87.0 |  |

Data warnings:
- keltner_breakout@v3|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
