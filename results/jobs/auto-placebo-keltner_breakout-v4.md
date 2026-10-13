# JOB auto-placebo-keltner_breakout-v4 | placebo | keltner_breakout@v4 | 2026-10-13 13:08 UTC | 60 runs in 152s
Q: Does keltner_breakout@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | 5Y | 2837 | +209.8 | +0.074 ±0.050 | screen ✓ |
| keltner_breakout@v4 | base | 10Y | 5220 | +276.8 | +0.053 ±0.037 | screen ✓ |
| keltner_breakout@v4 | flip | 5Y | 3690 | -427.7 | -0.116 ±0.031 |  |
| keltner_breakout@v4 | flip | 10Y | 6940 | -1008.5 | -0.145 ±0.023 |  |
| keltner_breakout@v4 | anytime | 5Y | 17876 | -318.4 | -0.018 ±0.016 |  |
| keltner_breakout@v4 | anytime | 10Y | 33616 | -1618.2 | -0.048 ±0.012 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v4 | 5Y | 2737 (100 + 953 unpaired) | +0.081 | -0.097 | -0.008 | +0.029 | 0.001 | beats the placebo |
| keltner_breakout@v4 | 10Y | 5059 (161 + 1881 unpaired) | +0.055 | -0.148 | -0.047 | -0.018 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v4 (timing) | 5Y | 2837 | 17876 | +0.074 | -0.018 | -0.019 | +0.018 | 0.001 | beats any moment |
| keltner_breakout@v4 (timing) | 10Y | 5220 | 33616 | +0.053 | -0.048 | -0.048 | -0.021 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | BTCUSD | H1 | 5Y | 400 | +28.1 | +0.070 ±0.149 | 1.127 | 18.0 |  |
| keltner_breakout@v4 | base | BTCUSD | H1 | 10Y | 639 | +65.9 | +0.103 ±0.130 | 1.185 | 18.0 | ! |
| keltner_breakout@v4 | base | BTCUSD | H4 | 5Y | 117 | +45.7 | +0.391 ±0.347 | 1.771 | 8.6 |  |
| keltner_breakout@v4 | base | BTCUSD | H4 | 10Y | 222 | +77.7 | +0.350 ±0.241 | 1.672 | 9.3 | ! |
| keltner_breakout@v4 | base | XAUUSD | H1 | 5Y | 454 | +31.8 | +0.070 ±0.127 | 1.127 | 53.4 |  |
| keltner_breakout@v4 | base | XAUUSD | H1 | 10Y | 822 | +70.5 | +0.086 ±0.097 | 1.156 | 53.4 |  |
| keltner_breakout@v4 | base | XAUUSD | H4 | 5Y | 155 | +27.2 | +0.176 ±0.190 | 1.409 | 17.8 |  |
| keltner_breakout@v4 | base | XAUUSD | H4 | 10Y | 289 | +29.1 | +0.101 ±0.144 | 1.216 | 22.7 |  |
| keltner_breakout@v4 | base | NAS100 | H1 | 5Y | 447 | +39.0 | +0.087 ±0.126 | 1.165 | 39.1 |  |
| keltner_breakout@v4 | base | NAS100 | H1 | 10Y | 908 | -2.7 | -0.003 ±0.080 | 0.994 | 50.0 |  |
| keltner_breakout@v4 | base | NAS100 | H4 | 5Y | 168 | +22.4 | +0.133 ±0.153 | 1.334 | 14.1 |  |
| keltner_breakout@v4 | base | NAS100 | H4 | 10Y | 340 | +1.6 | +0.005 ±0.102 | 1.01 | 28.1 |  |
| keltner_breakout@v4 | base | XTIUSD | H1 | 5Y | 448 | -55.1 | -0.123 ±0.104 | 0.786 | 68.6 |  |
| keltner_breakout@v4 | base | XTIUSD | H1 | 10Y | 751 | -64.2 | -0.085 ±0.086 | 0.85 | 82.1 | ! |
| keltner_breakout@v4 | base | XTIUSD | H4 | 5Y | 135 | -8.4 | -0.062 ±0.211 | 0.884 | 23.9 |  |
| keltner_breakout@v4 | base | XTIUSD | H4 | 10Y | 241 | -15.8 | -0.065 ±0.144 | 0.878 | 33.6 | ! |
| keltner_breakout@v4 | base | GER40 | H1 | 5Y | 385 | +54.7 | +0.142 ±0.145 | 1.274 | 15.3 |  |
| keltner_breakout@v4 | base | GER40 | H1 | 10Y | 760 | +60.0 | +0.079 ±0.101 | 1.142 | 44.6 |  |
| keltner_breakout@v4 | base | GER40 | H4 | 5Y | 128 | +24.4 | +0.191 ±0.202 | 1.441 | 10.1 |  |
| keltner_breakout@v4 | base | GER40 | H4 | 10Y | 248 | +54.5 | +0.220 ±0.144 | 1.529 | 11.6 |  |
| keltner_breakout@v4 | flip | BTCUSD | H1 | 5Y | 531 | -31.9 | -0.060 ±0.085 | 0.896 | 49.3 |  |
| keltner_breakout@v4 | flip | BTCUSD | H1 | 10Y | 913 | -216.4 | -0.237 ±0.062 | 0.638 | 227.9 | ! |
| keltner_breakout@v4 | flip | BTCUSD | H4 | 5Y | 145 | -7.9 | -0.055 ±0.159 | 0.899 | 24.2 |  |
| keltner_breakout@v4 | flip | BTCUSD | H4 | 10Y | 292 | -62.0 | -0.212 ±0.103 | 0.641 | 74.1 | ! |
| keltner_breakout@v4 | flip | XAUUSD | H1 | 5Y | 601 | -50.6 | -0.084 ±0.080 | 0.856 | 58.0 |  |
| keltner_breakout@v4 | flip | XAUUSD | H1 | 10Y | 1126 | -139.2 | -0.124 ±0.057 | 0.794 | 139.3 |  |
| keltner_breakout@v4 | flip | XAUUSD | H4 | 5Y | 196 | -45.7 | -0.233 ±0.119 | 0.598 | 51.2 |  |
| keltner_breakout@v4 | flip | XAUUSD | H4 | 10Y | 354 | -56.8 | -0.161 ±0.094 | 0.711 | 58.5 |  |
| keltner_breakout@v4 | flip | NAS100 | H1 | 5Y | 581 | -75.2 | -0.129 ±0.084 | 0.787 | 84.9 |  |
| keltner_breakout@v4 | flip | NAS100 | H1 | 10Y | 1195 | -181.1 | -0.152 ±0.057 | 0.754 | 190.2 |  |
| keltner_breakout@v4 | flip | NAS100 | H4 | 5Y | 195 | -25.8 | -0.132 ±0.131 | 0.757 | 34.3 |  |
| keltner_breakout@v4 | flip | NAS100 | H4 | 10Y | 398 | -24.9 | -0.062 ±0.099 | 0.878 | 47.1 |  |
| keltner_breakout@v4 | flip | XTIUSD | H1 | 5Y | 593 | -46.9 | -0.079 ±0.078 | 0.86 | 64.2 |  |
| keltner_breakout@v4 | flip | XTIUSD | H1 | 10Y | 1017 | -127.9 | -0.126 ±0.059 | 0.786 | 148.0 | ! |
| keltner_breakout@v4 | flip | XTIUSD | H4 | 5Y | 152 | -11.0 | -0.072 ±0.146 | 0.858 | 19.5 |  |
| keltner_breakout@v4 | flip | XTIUSD | H4 | 10Y | 280 | -28.8 | -0.103 ±0.104 | 0.802 | 31.8 | ! |
| keltner_breakout@v4 | flip | GER40 | H1 | 5Y | 544 | -127.6 | -0.235 ±0.078 | 0.632 | 127.8 |  |
| keltner_breakout@v4 | flip | GER40 | H1 | 10Y | 1063 | -144.2 | -0.136 ±0.059 | 0.776 | 153.7 |  |
| keltner_breakout@v4 | flip | GER40 | H4 | 5Y | 152 | -5.0 | -0.033 ±0.139 | 0.93 | 19.8 |  |
| keltner_breakout@v4 | flip | GER40 | H4 | 10Y | 302 | -27.1 | -0.090 ±0.105 | 0.826 | 32.9 |  |
| keltner_breakout@v4 | anytime | BTCUSD | H1 | 5Y | 2415 | -100.9 | -0.042 ±0.044 | 0.904 | 111.8 |  |
| keltner_breakout@v4 | anytime | BTCUSD | H1 | 10Y | 4143 | -436.6 | -0.105 ±0.035 | 0.781 | 437.1 | ! |
| keltner_breakout@v4 | anytime | BTCUSD | H4 | 5Y | 1288 | -46.9 | -0.036 ±0.057 | 0.911 | 71.2 |  |
| keltner_breakout@v4 | anytime | BTCUSD | H4 | 10Y | 2151 | -218.9 | -0.102 ±0.045 | 0.783 | 241.9 | ! |
| keltner_breakout@v4 | anytime | XAUUSD | H1 | 5Y | 2343 | +28.9 | +0.012 ±0.047 | 1.029 | 123.2 |  |
| keltner_breakout@v4 | anytime | XAUUSD | H1 | 10Y | 4700 | -105.5 | -0.022 ±0.033 | 0.949 | 248.2 |  |
| keltner_breakout@v4 | anytime | XAUUSD | H4 | 5Y | 1219 | +51.8 | +0.042 ±0.055 | 1.115 | 60.4 |  |
| keltner_breakout@v4 | anytime | XAUUSD | H4 | 10Y | 2434 | -26.5 | -0.011 ±0.038 | 0.972 | 130.2 |  |
| keltner_breakout@v4 | anytime | NAS100 | H1 | 5Y | 2320 | +4.7 | +0.002 ±0.048 | 1.004 | 69.9 |  |
| keltner_breakout@v4 | anytime | NAS100 | H1 | 10Y | 4604 | -188.9 | -0.041 ±0.032 | 0.91 | 245.5 |  |
| keltner_breakout@v4 | anytime | NAS100 | H4 | 5Y | 1161 | +21.6 | +0.019 ±0.057 | 1.044 | 37.8 |  |
| keltner_breakout@v4 | anytime | NAS100 | H4 | 10Y | 2330 | -49.0 | -0.021 ±0.039 | 0.951 | 90.9 |  |
| keltner_breakout@v4 | anytime | XTIUSD | H1 | 5Y | 2365 | -142.7 | -0.060 ±0.043 | 0.871 | 181.2 |  |
| keltner_breakout@v4 | anytime | XTIUSD | H1 | 10Y | 4088 | -279.7 | -0.068 ±0.033 | 0.851 | 320.6 | ! |
| keltner_breakout@v4 | anytime | XTIUSD | H4 | 5Y | 1229 | -33.3 | -0.027 ±0.052 | 0.934 | 73.1 |  |
| keltner_breakout@v4 | anytime | XTIUSD | H4 | 10Y | 2135 | -73.0 | -0.034 ±0.039 | 0.917 | 111.8 | ! |
| keltner_breakout@v4 | anytime | GER40 | H1 | 5Y | 2271 | -89.3 | -0.039 ±0.050 | 0.917 | 127.5 |  |
| keltner_breakout@v4 | anytime | GER40 | H1 | 10Y | 4546 | -195.5 | -0.043 ±0.034 | 0.908 | 237.7 |  |
| keltner_breakout@v4 | anytime | GER40 | H4 | 5Y | 1265 | -12.2 | -0.010 ±0.053 | 0.976 | 52.3 |  |
| keltner_breakout@v4 | anytime | GER40 | H4 | 10Y | 2485 | -44.5 | -0.018 ±0.039 | 0.956 | 83.5 |  |

Data warnings:
- keltner_breakout@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|flip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|anytime|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|anytime|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
