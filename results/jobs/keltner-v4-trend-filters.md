# JOB keltner-v4-trend-filters | filter | keltner_breakout@v4 | 2026-10-14 01:00 UTC | 100 runs in 450s
Q: Does keltner_breakout@v4 do better when the H4 Supertrend is up, or the close is above the EMA 200?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | 5Y | 2837 | +209.8 | +0.074 ±0.050 | screen ✓ |
| keltner_breakout@v4 | base | 10Y | 5220 | +276.8 | +0.053 ±0.037 | screen ✓ |
| keltner_breakout@v4 | +st_h4_up | 5Y | 2170 | +185.4 | +0.085 ±0.058 | screen ✓ |
| keltner_breakout@v4 | +st_h4_up | 10Y | 4056 | +179.0 | +0.044 ±0.042 | screen ✓ |
| keltner_breakout@v4 | -st_h4_up | 5Y | 893 | +6.7 | +0.007 |  |
| keltner_breakout@v4 | -st_h4_up | 10Y | 1575 | +45.5 | +0.029 |  |
| keltner_breakout@v4 | +above_ema | 5Y | 2509 | +192.1 | +0.077 ±0.054 | screen ✓ |
| keltner_breakout@v4 | +above_ema | 10Y | 4649 | +248.7 | +0.054 ±0.039 | screen ✓ |
| keltner_breakout@v4 | -above_ema | 5Y | 449 | +17.1 | +0.038 ±0.121 |  |
| keltner_breakout@v4 | -above_ema | 10Y | 764 | +13.4 | +0.018 ±0.093 |  |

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
| keltner_breakout@v4 | +st_h4_up | BTCUSD | H1 | 5Y | 254 | +50.2 | +0.198 ±0.214 | 1.354 | 18.7 |  |
| keltner_breakout@v4 | +st_h4_up | BTCUSD | H1 | 10Y | 423 | +70.9 | +0.168 ±0.177 | 1.285 | 30.6 | ! |
| keltner_breakout@v4 | +st_h4_up | BTCUSD | H4 | 5Y | 117 | +45.7 | +0.391 ±0.347 | 1.771 | 8.6 |  |
| keltner_breakout@v4 | +st_h4_up | BTCUSD | H4 | 10Y | 221 | +78.9 | +0.357 ±0.242 | 1.689 | 9.3 | ! |
| keltner_breakout@v4 | +st_h4_up | XAUUSD | H1 | 5Y | 316 | +33.4 | +0.106 ±0.154 | 1.19 | 46.0 |  |
| keltner_breakout@v4 | +st_h4_up | XAUUSD | H1 | 10Y | 579 | +55.6 | +0.096 ±0.116 | 1.175 | 53.8 |  |
| keltner_breakout@v4 | +st_h4_up | XAUUSD | H4 | 5Y | 155 | +27.2 | +0.176 ±0.190 | 1.409 | 17.8 |  |
| keltner_breakout@v4 | +st_h4_up | XAUUSD | H4 | 10Y | 288 | +29.1 | +0.101 ±0.145 | 1.216 | 22.6 |  |
| keltner_breakout@v4 | +st_h4_up | NAS100 | H1 | 5Y | 321 | +6.8 | +0.021 ±0.147 | 1.038 | 31.3 |  |
| keltner_breakout@v4 | +st_h4_up | NAS100 | H1 | 10Y | 657 | -46.3 | -0.071 ±0.091 | 0.876 | 55.9 |  |
| keltner_breakout@v4 | +st_h4_up | NAS100 | H4 | 5Y | 168 | +22.2 | +0.132 ±0.153 | 1.332 | 14.1 |  |
| keltner_breakout@v4 | +st_h4_up | NAS100 | H4 | 10Y | 340 | +1.4 | +0.004 ±0.102 | 1.009 | 28.1 |  |
| keltner_breakout@v4 | +st_h4_up | XTIUSD | H1 | 5Y | 309 | -71.4 | -0.231 ±0.114 | 0.617 | 82.0 |  |
| keltner_breakout@v4 | +st_h4_up | XTIUSD | H1 | 10Y | 528 | -104.8 | -0.199 ±0.094 | 0.671 | 112.8 | ! |
| keltner_breakout@v4 | +st_h4_up | XTIUSD | H4 | 5Y | 135 | -8.4 | -0.062 ±0.211 | 0.884 | 23.9 |  |
| keltner_breakout@v4 | +st_h4_up | XTIUSD | H4 | 10Y | 241 | -15.8 | -0.065 ±0.144 | 0.878 | 33.6 | ! |
| keltner_breakout@v4 | +st_h4_up | GER40 | H1 | 5Y | 267 | +55.3 | +0.207 ±0.178 | 1.403 | 12.2 |  |
| keltner_breakout@v4 | +st_h4_up | GER40 | H1 | 10Y | 531 | +55.5 | +0.105 ±0.123 | 1.187 | 36.3 |  |
| keltner_breakout@v4 | +st_h4_up | GER40 | H4 | 5Y | 128 | +24.4 | +0.191 ±0.202 | 1.441 | 10.1 |  |
| keltner_breakout@v4 | +st_h4_up | GER40 | H4 | 10Y | 248 | +54.5 | +0.220 ±0.144 | 1.529 | 11.6 |  |
| keltner_breakout@v4 | -st_h4_up | BTCUSD | H1 | 5Y | 177 | -37.1 | -0.209 ±0.151 | 0.64 | 49.1 |  |
| keltner_breakout@v4 | -st_h4_up | BTCUSD | H1 | 10Y | 275 | -28.5 | -0.104 ±0.142 | 0.809 | 49.1 | ! |
| keltner_breakout@v4 | -st_h4_up | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | BTCUSD | H4 | 10Y | 1 | -1.1 | -1.148 | 0.0 | 1.1 | n<100 ! |
| keltner_breakout@v4 | -st_h4_up | XAUUSD | H1 | 5Y | 175 | +3.6 | +0.020 ±0.197 | 1.038 | 29.7 |  |
| keltner_breakout@v4 | -st_h4_up | XAUUSD | H1 | 10Y | 327 | +10.4 | +0.032 ±0.146 | 1.059 | 29.7 |  |
| keltner_breakout@v4 | -st_h4_up | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | XAUUSD | H4 | 10Y | 1 | -0.0 | -0.023 | 0.0 | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | NAS100 | H1 | 5Y | 174 | +27.3 | +0.157 ±0.203 | 1.325 | 17.2 |  |
| keltner_breakout@v4 | -st_h4_up | NAS100 | H1 | 10Y | 338 | +32.0 | +0.095 ±0.140 | 1.193 | 22.8 |  |
| keltner_breakout@v4 | -st_h4_up | NAS100 | H4 | 5Y | 1 | +0.7 | +0.737 | - | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | NAS100 | H4 | 10Y | 1 | +0.7 | +0.737 | - | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | XTIUSD | H1 | 5Y | 205 | +7.1 | +0.035 ±0.171 | 1.064 | 15.5 |  |
| keltner_breakout@v4 | -st_h4_up | XTIUSD | H1 | 10Y | 321 | +19.1 | +0.060 ±0.141 | 1.115 | 19.7 | ! |
| keltner_breakout@v4 | -st_h4_up | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | XTIUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_breakout@v4 | -st_h4_up | GER40 | H1 | 5Y | 161 | +5.0 | +0.031 ±0.207 | 1.06 | 15.6 |  |
| keltner_breakout@v4 | -st_h4_up | GER40 | H1 | 10Y | 311 | +12.9 | +0.042 ±0.148 | 1.077 | 23.8 |  |
| keltner_breakout@v4 | -st_h4_up | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v4 | -st_h4_up | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v4 | +above_ema | BTCUSD | H1 | 5Y | 341 | +37.8 | +0.111 ±0.169 | 1.199 | 14.8 |  |
| keltner_breakout@v4 | +above_ema | BTCUSD | H1 | 10Y | 556 | +54.2 | +0.098 ±0.142 | 1.168 | 26.4 | ! |
| keltner_breakout@v4 | +above_ema | BTCUSD | H4 | 5Y | 94 | +48.3 | +0.514 ±0.399 | 2.08 | 5.6 | n<100 |
| keltner_breakout@v4 | +above_ema | BTCUSD | H4 | 10Y | 183 | +82.0 | +0.448 ±0.276 | 1.885 | 8.8 | ! |
| keltner_breakout@v4 | +above_ema | XAUUSD | H1 | 5Y | 415 | +18.0 | +0.043 ±0.131 | 1.077 | 57.5 |  |
| keltner_breakout@v4 | +above_ema | XAUUSD | H1 | 10Y | 743 | +52.7 | +0.071 ±0.102 | 1.128 | 68.7 |  |
| keltner_breakout@v4 | +above_ema | XAUUSD | H4 | 5Y | 144 | +19.6 | +0.136 ±0.190 | 1.312 | 16.3 |  |
| keltner_breakout@v4 | +above_ema | XAUUSD | H4 | 10Y | 263 | +25.1 | +0.095 ±0.151 | 1.205 | 21.0 |  |
| keltner_breakout@v4 | +above_ema | NAS100 | H1 | 5Y | 402 | +27.6 | +0.069 ±0.134 | 1.127 | 40.4 |  |
| keltner_breakout@v4 | +above_ema | NAS100 | H1 | 10Y | 826 | -10.0 | -0.012 ±0.084 | 0.978 | 46.3 |  |
| keltner_breakout@v4 | +above_ema | NAS100 | H4 | 5Y | 151 | +23.7 | +0.157 ±0.160 | 1.417 | 11.1 |  |
| keltner_breakout@v4 | +above_ema | NAS100 | H4 | 10Y | 319 | +5.1 | +0.016 ±0.105 | 1.036 | 26.1 |  |
| keltner_breakout@v4 | +above_ema | XTIUSD | H1 | 5Y | 383 | -73.5 | -0.192 ±0.110 | 0.682 | 84.9 |  |
| keltner_breakout@v4 | +above_ema | XTIUSD | H1 | 10Y | 642 | -83.5 | -0.130 ±0.090 | 0.777 | 95.9 | ! |
| keltner_breakout@v4 | +above_ema | XTIUSD | H4 | 5Y | 121 | -4.4 | -0.036 ±0.230 | 0.932 | 18.8 |  |
| keltner_breakout@v4 | +above_ema | XTIUSD | H4 | 10Y | 217 | -21.9 | -0.101 ±0.152 | 0.816 | 36.3 | ! |
| keltner_breakout@v4 | +above_ema | GER40 | H1 | 5Y | 338 | +70.0 | +0.207 ±0.162 | 1.409 | 15.5 |  |
| keltner_breakout@v4 | +above_ema | GER40 | H1 | 10Y | 672 | +90.9 | +0.135 ±0.110 | 1.25 | 29.8 |  |
| keltner_breakout@v4 | +above_ema | GER40 | H4 | 5Y | 120 | +24.9 | +0.207 ±0.211 | 1.485 | 6.0 |  |
| keltner_breakout@v4 | +above_ema | GER40 | H4 | 10Y | 228 | +54.1 | +0.237 ±0.152 | 1.575 | 6.7 |  |
| keltner_breakout@v4 | -above_ema | BTCUSD | H1 | 5Y | 73 | -14.9 | -0.204 ±0.246 | 0.642 | 24.8 | n<100 |
| keltner_breakout@v4 | -above_ema | BTCUSD | H1 | 10Y | 107 | -3.6 | -0.033 ±0.255 | 0.933 | 24.8 | ! |
| keltner_breakout@v4 | -above_ema | BTCUSD | H4 | 5Y | 28 | +3.8 | +0.135 ±0.673 | 1.245 | 5.8 | n<100 |
| keltner_breakout@v4 | -above_ema | BTCUSD | H4 | 10Y | 45 | +2.9 | +0.065 ±0.467 | 1.115 | 7.6 | n<100 ! |
| keltner_breakout@v4 | -above_ema | XAUUSD | H1 | 5Y | 58 | +13.0 | +0.224 ±0.408 | 1.489 | 10.3 | n<100 |
| keltner_breakout@v4 | -above_ema | XAUUSD | H1 | 10Y | 118 | +7.7 | +0.065 ±0.254 | 1.125 | 20.6 |  |
| keltner_breakout@v4 | -above_ema | XAUUSD | H4 | 5Y | 14 | +8.0 | +0.569 ±0.845 | 2.359 | 3.2 | n<100 |
| keltner_breakout@v4 | -above_ema | XAUUSD | H4 | 10Y | 31 | +5.6 | +0.180 ±0.449 | 1.393 | 4.5 | n<100 |
| keltner_breakout@v4 | -above_ema | NAS100 | H1 | 5Y | 67 | +14.9 | +0.222 ±0.375 | 1.47 | 11.4 | n<100 |
| keltner_breakout@v4 | -above_ema | NAS100 | H1 | 10Y | 115 | +7.1 | +0.061 ±0.249 | 1.124 | 15.3 |  |
| keltner_breakout@v4 | -above_ema | NAS100 | H4 | 5Y | 18 | +0.0 | +0.001 ±0.500 | 1.002 | 3.0 | n<100 |
| keltner_breakout@v4 | -above_ema | NAS100 | H4 | 10Y | 25 | -2.2 | -0.087 ±0.391 | 0.847 | 4.3 | n<100 |
| keltner_breakout@v4 | -above_ema | XTIUSD | H1 | 5Y | 94 | +10.4 | +0.110 ±0.238 | 1.233 | 10.7 | n<100 |
| keltner_breakout@v4 | -above_ema | XTIUSD | H1 | 10Y | 148 | +13.6 | +0.092 ±0.212 | 1.183 | 17.2 | ! |
| keltner_breakout@v4 | -above_ema | XTIUSD | H4 | 5Y | 22 | -5.0 | -0.225 ±0.367 | 0.609 | 7.1 | n<100 |
| keltner_breakout@v4 | -above_ema | XTIUSD | H4 | 10Y | 31 | +3.6 | +0.115 ±0.371 | 1.245 | 7.1 | n<100 ! |
| keltner_breakout@v4 | -above_ema | GER40 | H1 | 5Y | 65 | -10.9 | -0.167 ±0.262 | 0.711 | 16.5 | n<100 |
| keltner_breakout@v4 | -above_ema | GER40 | H1 | 10Y | 119 | -22.1 | -0.185 ±0.216 | 0.704 | 22.1 |  |
| keltner_breakout@v4 | -above_ema | GER40 | H4 | 5Y | 10 | -2.1 | -0.210 ±0.556 | 0.633 | 4.4 | n<100 |
| keltner_breakout@v4 | -above_ema | GER40 | H4 | 10Y | 25 | +0.7 | +0.029 ±0.373 | 1.065 | 6.6 | n<100 |

Data warnings:
- keltner_breakout@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|+st_h4_up|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|+st_h4_up|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|+st_h4_up|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|+st_h4_up|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|-st_h4_up|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|-st_h4_up|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|-st_h4_up|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|-st_h4_up|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|+above_ema|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|+above_ema|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|+above_ema|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|+above_ema|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|-above_ema|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|-above_ema|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|-above_ema|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|-above_ema|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
