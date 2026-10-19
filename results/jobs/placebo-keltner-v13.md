# JOB placebo-keltner-v13 | placebo | keltner_breakout@v13 | 2026-10-19 02:07 UTC | 60 runs in 914s
Q: Does keltner_breakout@v13's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v13 | base | 5Y | 987 | +192.2 | +0.195 ±0.092 | screen ✓ |
| keltner_breakout@v13 | base | 10Y | 1721 | +319.0 | +0.185 ±0.069 | screen ✓ |
| keltner_breakout@v13 | flip | 5Y | 1328 | -185.3 | -0.140 ±0.054 |  |
| keltner_breakout@v13 | flip | 10Y | 2339 | -430.5 | -0.184 ±0.040 |  |
| keltner_breakout@v13 | anytime | 5Y | 8686 | +148.6 | +0.017 ±0.024 | screen ✓ |
| keltner_breakout@v13 | anytime | 10Y | 15626 | -136.7 | -0.009 ±0.018 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v13 | 5Y | 966 (21 + 362 unpaired) | +0.179 | -0.158 | +0.011 | +0.076 | 0.001 | beats the placebo |
| keltner_breakout@v13 | 10Y | 1694 (27 + 645 unpaired) | +0.179 | -0.203 | -0.014 | +0.036 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v13 (timing) | 5Y | 987 | 8686 | +0.195 | +0.017 | +0.022 | +0.095 | 0.001 | beats any moment |
| keltner_breakout@v13 (timing) | 10Y | 1721 | 15626 | +0.185 | -0.009 | -0.008 | +0.045 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v13 | base | BTCUSD | H1 | 5Y | 131 | +43.0 | +0.328 ±0.324 | 1.684 | 12.6 |  |
| keltner_breakout@v13 | base | BTCUSD | H1 | 10Y | 232 | +83.8 | +0.361 ±0.241 | 1.738 | 12.6 | ! |
| keltner_breakout@v13 | base | BTCUSD | H4 | 5Y | 44 | +31.1 | +0.707 ±0.572 | 2.383 | 3.3 | n<100 |
| keltner_breakout@v13 | base | BTCUSD | H4 | 10Y | 92 | +46.7 | +0.508 ±0.345 | 2.031 | 8.1 | n<100 ! |
| keltner_breakout@v13 | base | XAUUSD | H1 | 5Y | 183 | +33.5 | +0.183 ±0.194 | 1.389 | 16.0 |  |
| keltner_breakout@v13 | base | XAUUSD | H1 | 10Y | 282 | +68.8 | +0.244 ±0.177 | 1.499 | 16.6 |  |
| keltner_breakout@v13 | base | XAUUSD | H4 | 5Y | 79 | +12.9 | +0.164 ±0.245 | 1.456 | 6.9 | n<100 |
| keltner_breakout@v13 | base | XAUUSD | H4 | 10Y | 113 | +26.5 | +0.235 ±0.243 | 1.581 | 9.1 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 5Y | 204 | +35.3 | +0.173 ±0.212 | 1.326 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 10Y | 380 | +51.5 | +0.135 ±0.141 | 1.266 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H4 | 5Y | 71 | +9.2 | +0.130 ±0.238 | 1.318 | 9.0 | n<100 |
| keltner_breakout@v13 | base | NAS100 | H4 | 10Y | 129 | +10.5 | +0.082 ±0.171 | 1.192 | 9.0 |  |
| keltner_breakout@v13 | base | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H1 | 10Y | 110 | -26.1 | -0.237 ±0.177 | 0.587 | 26.3 | ! |
| keltner_breakout@v13 | base | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H4 | 10Y | 36 | -14.9 | -0.415 ±0.232 | 0.339 | 16.3 | n<100 ! |
| keltner_breakout@v13 | base | GER40 | H1 | 5Y | 184 | +32.8 | +0.178 ±0.221 | 1.346 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H1 | 10Y | 256 | +58.5 | +0.228 ±0.190 | 1.442 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H4 | 5Y | 69 | +3.2 | +0.047 ±0.268 | 1.092 | 7.8 | n<100 |
| keltner_breakout@v13 | base | GER40 | H4 | 10Y | 91 | +13.7 | +0.151 ±0.232 | 1.329 | 7.8 | n<100 |
| keltner_breakout@v13 | flip | BTCUSD | H1 | 5Y | 175 | -30.8 | -0.176 ±0.147 | 0.724 | 32.0 |  |
| keltner_breakout@v13 | flip | BTCUSD | H1 | 10Y | 329 | -101.1 | -0.307 ±0.100 | 0.55 | 101.1 | ! |
| keltner_breakout@v13 | flip | BTCUSD | H4 | 5Y | 58 | -5.6 | -0.097 ±0.263 | 0.838 | 14.4 | n<100 |
| keltner_breakout@v13 | flip | BTCUSD | H4 | 10Y | 119 | -27.7 | -0.233 ±0.171 | 0.627 | 32.0 | ! |
| keltner_breakout@v13 | flip | XAUUSD | H1 | 5Y | 257 | -44.3 | -0.172 ±0.122 | 0.731 | 51.9 |  |
| keltner_breakout@v13 | flip | XAUUSD | H1 | 10Y | 406 | -86.0 | -0.212 ±0.097 | 0.676 | 87.9 |  |
| keltner_breakout@v13 | flip | XAUUSD | H4 | 5Y | 101 | -19.6 | -0.194 ±0.182 | 0.667 | 25.0 |  |
| keltner_breakout@v13 | flip | XAUUSD | H4 | 10Y | 148 | -23.8 | -0.161 ±0.153 | 0.722 | 27.9 |  |
| keltner_breakout@v13 | flip | NAS100 | H1 | 5Y | 296 | -29.7 | -0.100 ±0.126 | 0.835 | 48.5 |  |
| keltner_breakout@v13 | flip | NAS100 | H1 | 10Y | 534 | -91.1 | -0.171 ±0.090 | 0.735 | 109.0 |  |
| keltner_breakout@v13 | flip | NAS100 | H4 | 5Y | 81 | -3.6 | -0.044 ±0.239 | 0.917 | 17.7 | n<100 |
| keltner_breakout@v13 | flip | NAS100 | H4 | 10Y | 158 | -28.9 | -0.183 ±0.150 | 0.679 | 40.9 |  |
| keltner_breakout@v13 | flip | XTIUSD | H1 | 5Y | 23 | +0.9 | +0.040 ±0.443 | 1.073 | 6.5 | n<100 |
| keltner_breakout@v13 | flip | XTIUSD | H1 | 10Y | 145 | -13.8 | -0.095 ±0.157 | 0.835 | 27.4 | ! |
| keltner_breakout@v13 | flip | XTIUSD | H4 | 5Y | 4 | +2.1 | +0.521 ±0.971 | 3.028 | 1.0 | n<100 |
| keltner_breakout@v13 | flip | XTIUSD | H4 | 10Y | 42 | +0.8 | +0.019 ±0.273 | 1.039 | 6.5 | n<100 ! |
| keltner_breakout@v13 | flip | GER40 | H1 | 5Y | 250 | -46.8 | -0.187 ±0.121 | 0.7 | 49.4 |  |
| keltner_breakout@v13 | flip | GER40 | H1 | 10Y | 350 | -46.0 | -0.132 ±0.107 | 0.785 | 57.2 |  |
| keltner_breakout@v13 | flip | GER40 | H4 | 5Y | 83 | -7.9 | -0.095 ±0.174 | 0.801 | 13.4 | n<100 |
| keltner_breakout@v13 | flip | GER40 | H4 | 10Y | 108 | -12.8 | -0.119 ±0.160 | 0.764 | 17.8 |  |
| keltner_breakout@v13 | anytime | BTCUSD | H1 | 5Y | 1043 | -6.9 | -0.007 ±0.070 | 0.984 | 44.7 |  |
| keltner_breakout@v13 | anytime | BTCUSD | H1 | 10Y | 2083 | -118.1 | -0.057 ±0.052 | 0.877 | 162.7 | ! |
| keltner_breakout@v13 | anytime | BTCUSD | H4 | 5Y | 566 | +17.9 | +0.032 ±0.096 | 1.082 | 25.5 |  |
| keltner_breakout@v13 | anytime | BTCUSD | H4 | 10Y | 1104 | -36.9 | -0.033 ±0.065 | 0.924 | 83.2 | ! |
| keltner_breakout@v13 | anytime | XAUUSD | H1 | 5Y | 1274 | +120.6 | +0.095 ±0.069 | 1.228 | 31.4 |  |
| keltner_breakout@v13 | anytime | XAUUSD | H1 | 10Y | 2173 | +172.0 | +0.079 ±0.053 | 1.194 | 47.3 |  |
| keltner_breakout@v13 | anytime | XAUUSD | H4 | 5Y | 656 | +79.0 | +0.120 ±0.084 | 1.332 | 26.4 |  |
| keltner_breakout@v13 | anytime | XAUUSD | H4 | 10Y | 1110 | +99.6 | +0.090 ±0.064 | 1.246 | 38.9 |  |
| keltner_breakout@v13 | anytime | NAS100 | H1 | 5Y | 1520 | +23.0 | +0.015 ±0.060 | 1.034 | 36.7 |  |
| keltner_breakout@v13 | anytime | NAS100 | H1 | 10Y | 2878 | -77.6 | -0.027 ±0.042 | 0.941 | 116.7 |  |
| keltner_breakout@v13 | anytime | NAS100 | H4 | 5Y | 751 | +21.0 | +0.028 ±0.070 | 1.068 | 20.0 |  |
| keltner_breakout@v13 | anytime | NAS100 | H4 | 10Y | 1433 | -2.1 | -0.001 ±0.049 | 0.996 | 29.1 |  |
| keltner_breakout@v13 | anytime | XTIUSD | H1 | 5Y | 210 | -27.4 | -0.130 ±0.126 | 0.738 | 33.5 |  |
| keltner_breakout@v13 | anytime | XTIUSD | H1 | 10Y | 909 | -51.1 | -0.056 ±0.066 | 0.875 | 54.5 | ! |
| keltner_breakout@v13 | anytime | XTIUSD | H4 | 5Y | 118 | -7.5 | -0.063 ±0.145 | 0.845 | 13.9 |  |
| keltner_breakout@v13 | anytime | XTIUSD | H4 | 10Y | 480 | -11.1 | -0.023 ±0.079 | 0.943 | 23.2 | ! |
| keltner_breakout@v13 | anytime | GER40 | H1 | 5Y | 1627 | -55.5 | -0.034 ±0.061 | 0.929 | 84.5 |  |
| keltner_breakout@v13 | anytime | GER40 | H1 | 10Y | 2218 | -92.9 | -0.042 ±0.052 | 0.913 | 141.5 |  |
| keltner_breakout@v13 | anytime | GER40 | H4 | 5Y | 921 | -15.7 | -0.017 ±0.062 | 0.958 | 43.4 |  |
| keltner_breakout@v13 | anytime | GER40 | H4 | 10Y | 1238 | -18.6 | -0.015 ±0.054 | 0.963 | 54.6 |  |

Data warnings:
- keltner_breakout@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
