# JOB auto-placebo-keltner_breakout-v8 | placebo | keltner_breakout@v8 | 2026-10-16 12:39 UTC | 60 runs in 139s
Q: Does keltner_breakout@v8's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v8 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | screen ✓ |
| keltner_breakout@v8 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | screen ✓ |
| keltner_breakout@v8 | flip | 5Y | 2460 | -296.9 | -0.121 ±0.040 |  |
| keltner_breakout@v8 | flip | 10Y | 4602 | -757.8 | -0.165 ±0.029 |  |
| keltner_breakout@v8 | anytime | 5Y | 17876 | -318.4 | -0.018 ±0.016 |  |
| keltner_breakout@v8 | anytime | 10Y | 33616 | -1618.2 | -0.048 ±0.012 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v8 | 5Y | 1820 (40 + 640 unpaired) | +0.092 | -0.146 | -0.027 | +0.020 | 0.001 | beats the placebo |
| keltner_breakout@v8 | 10Y | 3389 (65 + 1213 unpaired) | +0.071 | -0.181 | -0.055 | -0.021 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v8 (timing) | 5Y | 1860 | 17876 | +0.095 | -0.018 | -0.018 | +0.029 | 0.001 | beats any moment |
| keltner_breakout@v8 (timing) | 10Y | 3454 | 33616 | +0.073 | -0.048 | -0.050 | -0.014 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v8 | base | BTCUSD | H1 | 5Y | 270 | +63.5 | +0.235 ±0.194 | 1.482 | 14.8 |  |
| keltner_breakout@v8 | base | BTCUSD | H1 | 10Y | 446 | +106.3 | +0.238 ±0.166 | 1.456 | 14.8 | ! |
| keltner_breakout@v8 | base | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v8 | base | BTCUSD | H4 | 10Y | 158 | +62.0 | +0.392 ±0.293 | 1.708 | 9.1 | ! |
| keltner_breakout@v8 | base | XAUUSD | H1 | 5Y | 311 | +9.0 | +0.029 ±0.139 | 1.055 | 37.8 |  |
| keltner_breakout@v8 | base | XAUUSD | H1 | 10Y | 567 | +34.7 | +0.061 ±0.111 | 1.112 | 39.8 |  |
| keltner_breakout@v8 | base | XAUUSD | H4 | 5Y | 111 | +8.0 | +0.072 ±0.198 | 1.174 | 12.7 |  |
| keltner_breakout@v8 | base | XAUUSD | H4 | 10Y | 196 | +16.9 | +0.086 ±0.162 | 1.193 | 14.0 |  |
| keltner_breakout@v8 | base | NAS100 | H1 | 5Y | 299 | +64.7 | +0.216 ±0.165 | 1.431 | 22.6 |  |
| keltner_breakout@v8 | base | NAS100 | H1 | 10Y | 602 | +45.6 | +0.076 ±0.105 | 1.145 | 30.2 |  |
| keltner_breakout@v8 | base | NAS100 | H4 | 5Y | 104 | +4.7 | +0.046 ±0.181 | 1.108 | 9.8 |  |
| keltner_breakout@v8 | base | NAS100 | H4 | 10Y | 200 | -7.8 | -0.039 ±0.129 | 0.917 | 14.3 |  |
| keltner_breakout@v8 | base | XTIUSD | H1 | 5Y | 283 | -53.1 | -0.188 ±0.117 | 0.668 | 58.2 |  |
| keltner_breakout@v8 | base | XTIUSD | H1 | 10Y | 487 | -76.0 | -0.156 ±0.094 | 0.726 | 91.0 | ! |
| keltner_breakout@v8 | base | XTIUSD | H4 | 5Y | 66 | -0.6 | -0.009 ±0.330 | 0.982 | 14.0 | n<100 |
| keltner_breakout@v8 | base | XTIUSD | H4 | 10Y | 135 | -4.9 | -0.037 ±0.193 | 0.927 | 22.6 | ! |
| keltner_breakout@v8 | base | GER40 | H1 | 5Y | 250 | +33.4 | +0.134 ±0.180 | 1.256 | 15.3 |  |
| keltner_breakout@v8 | base | GER40 | H1 | 10Y | 506 | +53.7 | +0.106 ±0.124 | 1.193 | 23.0 |  |
| keltner_breakout@v8 | base | GER40 | H4 | 5Y | 85 | +6.5 | +0.077 ±0.244 | 1.152 | 10.0 | n<100 |
| keltner_breakout@v8 | base | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.284 | 17.2 |  |
| keltner_breakout@v8 | flip | BTCUSD | H1 | 5Y | 365 | -66.4 | -0.182 ±0.102 | 0.716 | 73.7 |  |
| keltner_breakout@v8 | flip | BTCUSD | H1 | 10Y | 631 | -212.6 | -0.337 ±0.074 | 0.528 | 220.7 | ! |
| keltner_breakout@v8 | flip | BTCUSD | H4 | 5Y | 107 | -10.8 | -0.101 ±0.185 | 0.823 | 18.6 |  |
| keltner_breakout@v8 | flip | BTCUSD | H4 | 10Y | 205 | -48.4 | -0.236 ±0.130 | 0.624 | 55.7 | ! |
| keltner_breakout@v8 | flip | XAUUSD | H1 | 5Y | 421 | -39.5 | -0.094 ±0.098 | 0.846 | 57.1 |  |
| keltner_breakout@v8 | flip | XAUUSD | H1 | 10Y | 783 | -104.2 | -0.133 ±0.071 | 0.785 | 108.5 |  |
| keltner_breakout@v8 | flip | XAUUSD | H4 | 5Y | 137 | -24.3 | -0.178 ±0.154 | 0.688 | 28.9 |  |
| keltner_breakout@v8 | flip | XAUUSD | H4 | 10Y | 245 | -43.3 | -0.177 ±0.116 | 0.697 | 48.3 |  |
| keltner_breakout@v8 | flip | NAS100 | H1 | 5Y | 422 | -39.0 | -0.092 ±0.105 | 0.849 | 59.3 |  |
| keltner_breakout@v8 | flip | NAS100 | H1 | 10Y | 818 | -113.7 | -0.139 ±0.073 | 0.779 | 131.7 |  |
| keltner_breakout@v8 | flip | NAS100 | H4 | 5Y | 115 | -1.0 | -0.008 ±0.191 | 0.983 | 16.6 |  |
| keltner_breakout@v8 | flip | NAS100 | H4 | 10Y | 238 | -22.1 | -0.093 ±0.133 | 0.825 | 47.1 |  |
| keltner_breakout@v8 | flip | XTIUSD | H1 | 5Y | 364 | -29.2 | -0.080 ±0.102 | 0.862 | 31.4 |  |
| keltner_breakout@v8 | flip | XTIUSD | H1 | 10Y | 634 | -89.4 | -0.141 ±0.076 | 0.768 | 93.1 | ! |
| keltner_breakout@v8 | flip | XTIUSD | H4 | 5Y | 83 | -14.5 | -0.175 ±0.182 | 0.684 | 18.0 | n<100 |
| keltner_breakout@v8 | flip | XTIUSD | H4 | 10Y | 172 | -33.1 | -0.193 ±0.129 | 0.663 | 33.7 | ! |
| keltner_breakout@v8 | flip | GER40 | H1 | 5Y | 342 | -63.5 | -0.186 ±0.104 | 0.705 | 73.5 |  |
| keltner_breakout@v8 | flip | GER40 | H1 | 10Y | 684 | -65.2 | -0.095 ±0.079 | 0.844 | 86.2 |  |
| keltner_breakout@v8 | flip | GER40 | H4 | 5Y | 104 | -8.7 | -0.084 ±0.161 | 0.828 | 21.4 |  |
| keltner_breakout@v8 | flip | GER40 | H4 | 10Y | 192 | -25.9 | -0.135 ±0.123 | 0.745 | 30.9 |  |
| keltner_breakout@v8 | anytime | BTCUSD | H1 | 5Y | 2415 | -100.9 | -0.042 ±0.044 | 0.904 | 111.8 |  |
| keltner_breakout@v8 | anytime | BTCUSD | H1 | 10Y | 4143 | -436.6 | -0.105 ±0.035 | 0.781 | 437.1 | ! |
| keltner_breakout@v8 | anytime | BTCUSD | H4 | 5Y | 1288 | -46.9 | -0.036 ±0.057 | 0.911 | 71.2 |  |
| keltner_breakout@v8 | anytime | BTCUSD | H4 | 10Y | 2151 | -218.9 | -0.102 ±0.045 | 0.783 | 241.9 | ! |
| keltner_breakout@v8 | anytime | XAUUSD | H1 | 5Y | 2343 | +28.9 | +0.012 ±0.047 | 1.029 | 123.2 |  |
| keltner_breakout@v8 | anytime | XAUUSD | H1 | 10Y | 4700 | -105.5 | -0.022 ±0.033 | 0.949 | 248.2 |  |
| keltner_breakout@v8 | anytime | XAUUSD | H4 | 5Y | 1219 | +51.8 | +0.042 ±0.055 | 1.115 | 60.4 |  |
| keltner_breakout@v8 | anytime | XAUUSD | H4 | 10Y | 2434 | -26.5 | -0.011 ±0.038 | 0.972 | 130.2 |  |
| keltner_breakout@v8 | anytime | NAS100 | H1 | 5Y | 2320 | +4.7 | +0.002 ±0.048 | 1.004 | 69.9 |  |
| keltner_breakout@v8 | anytime | NAS100 | H1 | 10Y | 4604 | -188.9 | -0.041 ±0.032 | 0.91 | 245.5 |  |
| keltner_breakout@v8 | anytime | NAS100 | H4 | 5Y | 1161 | +21.6 | +0.019 ±0.057 | 1.044 | 37.8 |  |
| keltner_breakout@v8 | anytime | NAS100 | H4 | 10Y | 2330 | -49.0 | -0.021 ±0.039 | 0.951 | 90.9 |  |
| keltner_breakout@v8 | anytime | XTIUSD | H1 | 5Y | 2365 | -142.7 | -0.060 ±0.043 | 0.871 | 181.2 |  |
| keltner_breakout@v8 | anytime | XTIUSD | H1 | 10Y | 4088 | -279.7 | -0.068 ±0.033 | 0.851 | 320.6 | ! |
| keltner_breakout@v8 | anytime | XTIUSD | H4 | 5Y | 1229 | -33.3 | -0.027 ±0.052 | 0.934 | 73.1 |  |
| keltner_breakout@v8 | anytime | XTIUSD | H4 | 10Y | 2135 | -73.0 | -0.034 ±0.039 | 0.917 | 111.8 | ! |
| keltner_breakout@v8 | anytime | GER40 | H1 | 5Y | 2271 | -89.3 | -0.039 ±0.050 | 0.917 | 127.5 |  |
| keltner_breakout@v8 | anytime | GER40 | H1 | 10Y | 4546 | -195.5 | -0.043 ±0.034 | 0.908 | 237.7 |  |
| keltner_breakout@v8 | anytime | GER40 | H4 | 5Y | 1265 | -12.2 | -0.010 ±0.053 | 0.976 | 52.3 |  |
| keltner_breakout@v8 | anytime | GER40 | H4 | 10Y | 2485 | -44.5 | -0.018 ±0.039 | 0.956 | 83.5 |  |

Data warnings:
- keltner_breakout@v8|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
