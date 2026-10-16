# JOB auto-regime-keltner_breakout-v8 | filter | keltner_breakout@v8 | 2026-10-16 12:59 UTC | 140 runs in 899s
Q: Does keltner_breakout@v8 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v8 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | +2.11 | screen ✓ |
| keltner_breakout@v8 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | +2.20 | screen ✓ |
| keltner_breakout@v8 | +vol_calm | 5Y | 500 | +21.2 | +0.042 ±0.123 | +0.51 |  |
| keltner_breakout@v8 | +vol_calm | 10Y | 1004 | +91.9 | +0.092 ±0.091 | +1.55 | screen ✓ |
| keltner_breakout@v8 | -vol_calm | 5Y | 1516 | +164.2 | +0.108 ±0.068 | +2.24 | screen ✓ |
| keltner_breakout@v8 | -vol_calm | 10Y | 2735 | +189.4 | +0.069 ±0.050 | +1.91 | screen ✓ |
| keltner_breakout@v8 | +vol_expanding | 5Y | 706 | +64.2 | +0.091 ±0.094 | +1.42 | screen ✓ |
| keltner_breakout@v8 | +vol_expanding | 10Y | 1257 | +1.5 | +0.001 ±0.067 | +0.03 |  |
| keltner_breakout@v8 | -vol_expanding | 5Y | 1318 | +84.0 | +0.064 ±0.075 | +1.24 | screen ✓ |
| keltner_breakout@v8 | -vol_expanding | 10Y | 2477 | +194.0 | +0.078 ±0.056 | +2.05 | screen ✓ |
| keltner_breakout@v8 | +d1_uptrend | 5Y | 1341 | +179.8 | +0.134 ±0.075 | +2.59 | screen ✓ |
| keltner_breakout@v8 | +d1_uptrend | 10Y | 2383 | +228.2 | +0.096 ±0.055 | +2.48 | screen ✓ |
| keltner_breakout@v8 | -d1_uptrend | 5Y | 488 | +11.6 | +0.024 ±0.111 | +0.29 |  |
| keltner_breakout@v8 | -d1_uptrend | 10Y | 806 | +19.4 | +0.024 ±0.093 | +0.37 |  |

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
| keltner_breakout@v8 | +vol_calm | BTCUSD | H1 | 5Y | 53 | +9.2 | +0.173 ±0.448 | 1.321 | 6.9 | n<100 |
| keltner_breakout@v8 | +vol_calm | BTCUSD | H1 | 10Y | 116 | +30.3 | +0.261 ±0.316 | 1.51 | 9.4 | ! |
| keltner_breakout@v8 | +vol_calm | BTCUSD | H4 | 5Y | 25 | +9.2 | +0.369 ±0.870 | 1.586 | 5.2 | n<100 |
| keltner_breakout@v8 | +vol_calm | BTCUSD | H4 | 10Y | 54 | +11.4 | +0.211 ±0.569 | 1.308 | 8.2 | n<100 ! |
| keltner_breakout@v8 | +vol_calm | XAUUSD | H1 | 5Y | 60 | +7.3 | +0.121 ±0.429 | 1.2 | 19.0 | n<100 |
| keltner_breakout@v8 | +vol_calm | XAUUSD | H1 | 10Y | 106 | +29.1 | +0.275 ±0.336 | 1.492 | 23.1 |  |
| keltner_breakout@v8 | +vol_calm | XAUUSD | H4 | 5Y | 17 | -5.8 | -0.339 ±0.384 | 0.411 | 8.1 | n<100 |
| keltner_breakout@v8 | +vol_calm | XAUUSD | H4 | 10Y | 36 | +12.3 | +0.342 ±0.546 | 1.663 | 8.1 | n<100 |
| keltner_breakout@v8 | +vol_calm | NAS100 | H1 | 5Y | 97 | +17.1 | +0.176 ±0.286 | 1.333 | 8.8 | n<100 |
| keltner_breakout@v8 | +vol_calm | NAS100 | H1 | 10Y | 215 | +7.4 | +0.034 ±0.176 | 1.06 | 22.9 |  |
| keltner_breakout@v8 | +vol_calm | NAS100 | H4 | 5Y | 41 | -8.8 | -0.214 ±0.264 | 0.602 | 11.6 | n<100 |
| keltner_breakout@v8 | +vol_calm | NAS100 | H4 | 10Y | 90 | -15.2 | -0.169 ±0.178 | 0.677 | 16.5 | n<100 |
| keltner_breakout@v8 | +vol_calm | XTIUSD | H1 | 5Y | 71 | -17.5 | -0.247 ±0.258 | 0.613 | 22.8 | n<100 |
| keltner_breakout@v8 | +vol_calm | XTIUSD | H1 | 10Y | 118 | -18.6 | -0.158 ±0.222 | 0.753 | 35.5 | ! |
| keltner_breakout@v8 | +vol_calm | XTIUSD | H4 | 5Y | 15 | -9.1 | -0.608 ±0.327 | 0.164 | 9.1 | n<100 |
| keltner_breakout@v8 | +vol_calm | XTIUSD | H4 | 10Y | 36 | -11.0 | -0.305 ±0.257 | 0.463 | 13.6 | n<100 ! |
| keltner_breakout@v8 | +vol_calm | GER40 | H1 | 5Y | 83 | +11.4 | +0.137 ±0.284 | 1.278 | 8.2 | n<100 |
| keltner_breakout@v8 | +vol_calm | GER40 | H1 | 10Y | 170 | +31.6 | +0.186 ±0.227 | 1.343 | 14.0 |  |
| keltner_breakout@v8 | +vol_calm | GER40 | H4 | 5Y | 38 | +8.2 | +0.215 ±0.381 | 1.528 | 5.0 | n<100 |
| keltner_breakout@v8 | +vol_calm | GER40 | H4 | 10Y | 63 | +14.6 | +0.232 ±0.303 | 1.54 | 6.4 | n<100 |
| keltner_breakout@v8 | -vol_calm | BTCUSD | H1 | 5Y | 236 | +59.6 | +0.253 ±0.207 | 1.53 | 12.7 |  |
| keltner_breakout@v8 | -vol_calm | BTCUSD | H1 | 10Y | 366 | +75.2 | +0.205 ±0.181 | 1.386 | 17.6 | ! |
| keltner_breakout@v8 | -vol_calm | BTCUSD | H4 | 5Y | 59 | +35.3 | +0.598 ±0.482 | 2.21 | 5.6 | n<100 |
| keltner_breakout@v8 | -vol_calm | BTCUSD | H4 | 10Y | 110 | +65.9 | +0.599 ±0.358 | 2.238 | 5.6 | ! |
| keltner_breakout@v8 | -vol_calm | XAUUSD | H1 | 5Y | 273 | +2.4 | +0.009 ±0.135 | 1.017 | 32.0 |  |
| keltner_breakout@v8 | -vol_calm | XAUUSD | H1 | 10Y | 503 | +6.3 | +0.013 ±0.110 | 1.023 | 32.2 |  |
| keltner_breakout@v8 | -vol_calm | XAUUSD | H4 | 5Y | 96 | +11.8 | +0.122 ±0.219 | 1.308 | 10.5 | n<100 |
| keltner_breakout@v8 | -vol_calm | XAUUSD | H4 | 10Y | 165 | +9.7 | +0.059 ±0.157 | 1.138 | 13.1 |  |
| keltner_breakout@v8 | -vol_calm | NAS100 | H1 | 5Y | 234 | +49.6 | +0.212 ±0.188 | 1.426 | 21.8 |  |
| keltner_breakout@v8 | -vol_calm | NAS100 | H1 | 10Y | 449 | +39.1 | +0.087 ±0.122 | 1.174 | 21.8 |  |
| keltner_breakout@v8 | -vol_calm | NAS100 | H4 | 5Y | 71 | +12.9 | +0.182 ±0.226 | 1.503 | 7.9 | n<100 |
| keltner_breakout@v8 | -vol_calm | NAS100 | H4 | 10Y | 126 | +6.5 | +0.051 ±0.166 | 1.121 | 8.4 |  |
| keltner_breakout@v8 | -vol_calm | XTIUSD | H1 | 5Y | 240 | -43.2 | -0.180 ±0.124 | 0.674 | 48.8 |  |
| keltner_breakout@v8 | -vol_calm | XTIUSD | H1 | 10Y | 407 | -60.8 | -0.149 ±0.101 | 0.73 | 73.4 | ! |
| keltner_breakout@v8 | -vol_calm | XTIUSD | H4 | 5Y | 51 | +7.6 | +0.149 ±0.411 | 1.306 | 6.5 | n<100 |
| keltner_breakout@v8 | -vol_calm | XTIUSD | H4 | 10Y | 102 | +1.5 | +0.015 ±0.237 | 1.03 | 12.6 | ! |
| keltner_breakout@v8 | -vol_calm | GER40 | H1 | 5Y | 198 | +21.4 | +0.108 ±0.209 | 1.196 | 19.2 |  |
| keltner_breakout@v8 | -vol_calm | GER40 | H1 | 10Y | 396 | +34.2 | +0.086 ±0.140 | 1.155 | 23.1 |  |
| keltner_breakout@v8 | -vol_calm | GER40 | H4 | 5Y | 58 | +6.8 | +0.117 ±0.284 | 1.233 | 5.9 | n<100 |
| keltner_breakout@v8 | -vol_calm | GER40 | H4 | 10Y | 111 | +11.8 | +0.106 ±0.190 | 1.235 | 12.9 |  |
| keltner_breakout@v8 | +vol_expanding | BTCUSD | H1 | 5Y | 129 | +43.7 | +0.339 ±0.256 | 1.751 | 8.2 |  |
| keltner_breakout@v8 | +vol_expanding | BTCUSD | H1 | 10Y | 202 | +28.2 | +0.140 ±0.192 | 1.265 | 16.5 | ! |
| keltner_breakout@v8 | +vol_expanding | BTCUSD | H4 | 5Y | 29 | +6.9 | +0.239 ±0.559 | 1.467 | 4.1 | n<100 |
| keltner_breakout@v8 | +vol_expanding | BTCUSD | H4 | 10Y | 60 | +7.5 | +0.125 ±0.355 | 1.244 | 6.1 | n<100 ! |
| keltner_breakout@v8 | +vol_expanding | XAUUSD | H1 | 5Y | 151 | +0.0 | +0.000 ±0.175 | 1.0 | 15.4 |  |
| keltner_breakout@v8 | +vol_expanding | XAUUSD | H1 | 10Y | 268 | +8.4 | +0.032 ±0.140 | 1.063 | 15.4 |  |
| keltner_breakout@v8 | +vol_expanding | XAUUSD | H4 | 5Y | 43 | +16.3 | +0.380 ±0.370 | 2.191 | 5.9 | n<100 |
| keltner_breakout@v8 | +vol_expanding | XAUUSD | H4 | 10Y | 77 | +8.6 | +0.112 ±0.251 | 1.255 | 13.6 | n<100 |
| keltner_breakout@v8 | +vol_expanding | NAS100 | H1 | 5Y | 118 | +20.1 | +0.170 ±0.252 | 1.347 | 12.0 |  |
| keltner_breakout@v8 | +vol_expanding | NAS100 | H1 | 10Y | 209 | +5.8 | +0.028 ±0.175 | 1.054 | 25.2 |  |
| keltner_breakout@v8 | +vol_expanding | NAS100 | H4 | 5Y | 16 | +2.7 | +0.166 ±0.301 | 1.709 | 1.3 | n<100 |
| keltner_breakout@v8 | +vol_expanding | NAS100 | H4 | 10Y | 35 | +0.6 | +0.016 ±0.279 | 1.043 | 3.7 | n<100 |
| keltner_breakout@v8 | +vol_expanding | XTIUSD | H1 | 5Y | 108 | -22.7 | -0.210 ±0.157 | 0.591 | 26.9 |  |
| keltner_breakout@v8 | +vol_expanding | XTIUSD | H1 | 10Y | 187 | -36.4 | -0.195 ±0.127 | 0.629 | 39.6 | ! |
| keltner_breakout@v8 | +vol_expanding | XTIUSD | H4 | 5Y | 20 | +7.0 | +0.350 ±0.926 | 1.656 | 5.4 | n<100 |
| keltner_breakout@v8 | +vol_expanding | XTIUSD | H4 | 10Y | 37 | +1.6 | +0.044 ±0.533 | 1.081 | 11.2 | n<100 ! |
| keltner_breakout@v8 | +vol_expanding | GER40 | H1 | 5Y | 79 | -1.4 | -0.018 ±0.295 | 0.967 | 12.3 | n<100 |
| keltner_breakout@v8 | +vol_expanding | GER40 | H1 | 10Y | 152 | -13.0 | -0.086 ±0.193 | 0.85 | 25.9 |  |
| keltner_breakout@v8 | +vol_expanding | GER40 | H4 | 5Y | 13 | -8.4 | -0.644 ±0.418 | 0.239 | 8.4 | n<100 |
| keltner_breakout@v8 | +vol_expanding | GER40 | H4 | 10Y | 30 | -9.8 | -0.327 ±0.275 | 0.448 | 13.3 | n<100 |
| keltner_breakout@v8 | -vol_expanding | BTCUSD | H1 | 5Y | 167 | +16.6 | +0.099 ±0.254 | 1.185 | 21.2 |  |
| keltner_breakout@v8 | -vol_expanding | BTCUSD | H1 | 10Y | 289 | +76.8 | +0.266 ±0.225 | 1.502 | 21.2 | ! |
| keltner_breakout@v8 | -vol_expanding | BTCUSD | H4 | 5Y | 60 | +35.3 | +0.589 ±0.517 | 2.118 | 7.0 | n<100 |
| keltner_breakout@v8 | -vol_expanding | BTCUSD | H4 | 10Y | 109 | +57.6 | +0.529 ±0.382 | 1.946 | 8.2 | ! |
| keltner_breakout@v8 | -vol_expanding | XAUUSD | H1 | 5Y | 199 | -3.9 | -0.020 ±0.180 | 0.965 | 41.6 |  |
| keltner_breakout@v8 | -vol_expanding | XAUUSD | H1 | 10Y | 369 | +5.8 | +0.016 ±0.144 | 1.027 | 48.8 |  |
| keltner_breakout@v8 | -vol_expanding | XAUUSD | H4 | 5Y | 72 | -10.5 | -0.146 ±0.210 | 0.701 | 19.8 | n<100 |
| keltner_breakout@v8 | -vol_expanding | XAUUSD | H4 | 10Y | 127 | +5.6 | +0.044 ±0.202 | 1.095 | 20.1 |  |
| keltner_breakout@v8 | -vol_expanding | NAS100 | H1 | 5Y | 219 | +48.3 | +0.221 ±0.202 | 1.423 | 16.6 |  |
| keltner_breakout@v8 | -vol_expanding | NAS100 | H1 | 10Y | 457 | +30.1 | +0.066 ±0.124 | 1.121 | 30.0 |  |
| keltner_breakout@v8 | -vol_expanding | NAS100 | H4 | 5Y | 90 | +2.3 | +0.026 ±0.203 | 1.058 | 8.8 | n<100 |
| keltner_breakout@v8 | -vol_expanding | NAS100 | H4 | 10Y | 168 | -8.0 | -0.047 ±0.142 | 0.902 | 13.8 |  |
| keltner_breakout@v8 | -vol_expanding | XTIUSD | H1 | 5Y | 203 | -41.9 | -0.206 ±0.146 | 0.657 | 47.8 |  |
| keltner_breakout@v8 | -vol_expanding | XTIUSD | H1 | 10Y | 346 | -54.0 | -0.156 ±0.118 | 0.74 | 74.0 | ! |
| keltner_breakout@v8 | -vol_expanding | XTIUSD | H4 | 5Y | 47 | -9.6 | -0.203 ±0.250 | 0.633 | 10.6 | n<100 |
| keltner_breakout@v8 | -vol_expanding | XTIUSD | H4 | 10Y | 101 | -12.9 | -0.127 ±0.168 | 0.748 | 16.1 | ! |
| keltner_breakout@v8 | -vol_expanding | GER40 | H1 | 5Y | 189 | +32.5 | +0.172 ±0.214 | 1.331 | 15.9 |  |
| keltner_breakout@v8 | -vol_expanding | GER40 | H1 | 10Y | 384 | +65.4 | +0.170 ±0.149 | 1.316 | 17.4 |  |
| keltner_breakout@v8 | -vol_expanding | GER40 | H4 | 5Y | 72 | +14.9 | +0.207 ±0.272 | 1.464 | 6.1 | n<100 |
| keltner_breakout@v8 | -vol_expanding | GER40 | H4 | 10Y | 127 | +27.4 | +0.216 ±0.204 | 1.482 | 11.3 |  |
| keltner_breakout@v8 | +d1_uptrend | BTCUSD | H1 | 5Y | 175 | +55.3 | +0.316 ±0.267 | 1.644 | 12.4 |  |
| keltner_breakout@v8 | +d1_uptrend | BTCUSD | H1 | 10Y | 260 | +61.9 | +0.238 ±0.211 | 1.461 | 16.3 | ! |
| keltner_breakout@v8 | +d1_uptrend | BTCUSD | H4 | 5Y | 63 | +32.4 | +0.514 ±0.448 | 1.972 | 4.3 | n<100 |
| keltner_breakout@v8 | +d1_uptrend | BTCUSD | H4 | 10Y | 104 | +50.2 | +0.482 ±0.337 | 1.963 | 4.3 | ! |
| keltner_breakout@v8 | +d1_uptrend | XAUUSD | H1 | 5Y | 264 | -2.8 | -0.010 ±0.138 | 0.98 | 49.5 |  |
| keltner_breakout@v8 | +d1_uptrend | XAUUSD | H1 | 10Y | 436 | +26.7 | +0.061 ±0.124 | 1.116 | 54.7 |  |
| keltner_breakout@v8 | +d1_uptrend | XAUUSD | H4 | 5Y | 100 | -1.2 | -0.012 ±0.190 | 0.972 | 15.3 |  |
| keltner_breakout@v8 | +d1_uptrend | XAUUSD | H4 | 10Y | 157 | +16.6 | +0.106 ±0.182 | 1.24 | 17.8 |  |
| keltner_breakout@v8 | +d1_uptrend | NAS100 | H1 | 5Y | 237 | +42.8 | +0.181 ±0.194 | 1.341 | 22.8 |  |
| keltner_breakout@v8 | +d1_uptrend | NAS100 | H1 | 10Y | 468 | +36.7 | +0.078 ±0.123 | 1.148 | 26.9 |  |
| keltner_breakout@v8 | +d1_uptrend | NAS100 | H4 | 5Y | 85 | +8.7 | +0.102 ±0.209 | 1.251 | 8.8 | n<100 |
| keltner_breakout@v8 | +d1_uptrend | NAS100 | H4 | 10Y | 156 | +10.4 | +0.067 ±0.153 | 1.155 | 8.8 |  |
| keltner_breakout@v8 | +d1_uptrend | XTIUSD | H1 | 5Y | 101 | -9.5 | -0.094 ±0.222 | 0.829 | 16.6 |  |
| keltner_breakout@v8 | +d1_uptrend | XTIUSD | H1 | 10Y | 237 | -46.1 | -0.195 ±0.131 | 0.661 | 49.8 | ! |
| keltner_breakout@v8 | +d1_uptrend | XTIUSD | H4 | 5Y | 32 | +6.2 | +0.193 ±0.613 | 1.361 | 8.6 | n<100 |
| keltner_breakout@v8 | +d1_uptrend | XTIUSD | H4 | 10Y | 80 | -7.8 | -0.098 ±0.278 | 0.821 | 21.3 | n<100 ! |
| keltner_breakout@v8 | +d1_uptrend | GER40 | H1 | 5Y | 208 | +38.9 | +0.187 ±0.205 | 1.364 | 13.5 |  |
| keltner_breakout@v8 | +d1_uptrend | GER40 | H1 | 10Y | 359 | +64.2 | +0.179 ±0.153 | 1.337 | 13.5 |  |
| keltner_breakout@v8 | +d1_uptrend | GER40 | H4 | 5Y | 76 | +8.9 | +0.118 ±0.257 | 1.243 | 7.8 | n<100 |
| keltner_breakout@v8 | +d1_uptrend | GER40 | H4 | 10Y | 126 | +15.5 | +0.123 ±0.192 | 1.265 | 9.7 |  |
| keltner_breakout@v8 | -d1_uptrend | BTCUSD | H1 | 5Y | 98 | +7.1 | +0.073 ±0.246 | 1.149 | 9.1 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | BTCUSD | H1 | 10Y | 155 | +35.4 | +0.229 ±0.279 | 1.453 | 13.0 | ! |
| keltner_breakout@v8 | -d1_uptrend | BTCUSD | H4 | 5Y | 20 | +9.7 | +0.487 ±1.037 | 1.878 | 5.7 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | BTCUSD | H4 | 10Y | 43 | +10.5 | +0.244 ±0.649 | 1.39 | 8.2 | n<100 ! |
| keltner_breakout@v8 | -d1_uptrend | XAUUSD | H1 | 5Y | 50 | +11.3 | +0.226 ±0.469 | 1.391 | 10.7 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | XAUUSD | H1 | 10Y | 97 | +9.7 | +0.100 ±0.293 | 1.171 | 12.4 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | XAUUSD | H4 | 5Y | 13 | +11.3 | +0.868 ±0.905 | 4.034 | 2.5 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | XAUUSD | H4 | 10Y | 27 | +7.2 | +0.266 ±0.508 | 1.621 | 5.6 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | NAS100 | H1 | 5Y | 64 | +20.6 | +0.322 ±0.291 | 1.801 | 3.2 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | NAS100 | H1 | 10Y | 84 | +23.3 | +0.278 ±0.249 | 1.687 | 5.8 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | NAS100 | H4 | 5Y | 19 | -3.9 | -0.207 ±0.323 | 0.572 | 7.1 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | NAS100 | H4 | 10Y | 26 | -7.9 | -0.302 ±0.265 | 0.441 | 8.4 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | XTIUSD | H1 | 5Y | 148 | -40.0 | -0.270 ±0.144 | 0.536 | 40.0 |  |
| keltner_breakout@v8 | -d1_uptrend | XTIUSD | H1 | 10Y | 217 | -45.6 | -0.210 ±0.129 | 0.64 | 45.6 | ! |
| keltner_breakout@v8 | -d1_uptrend | XTIUSD | H4 | 5Y | 22 | +0.7 | +0.032 ±0.389 | 1.076 | 2.1 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | XTIUSD | H4 | 10Y | 37 | +0.4 | +0.011 ±0.278 | 1.028 | 4.2 | n<100 ! |
| keltner_breakout@v8 | -d1_uptrend | GER40 | H1 | 5Y | 44 | -3.1 | -0.071 ±0.357 | 0.872 | 10.6 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | GER40 | H1 | 10Y | 96 | -10.7 | -0.112 ±0.232 | 0.808 | 18.3 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | GER40 | H4 | 5Y | 10 | -2.1 | -0.213 ±0.729 | 0.662 | 6.2 | n<100 |
| keltner_breakout@v8 | -d1_uptrend | GER40 | H4 | 10Y | 24 | -2.9 | -0.120 ±0.418 | 0.779 | 8.5 | n<100 |

Data warnings:
- keltner_breakout@v8|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|+vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|+vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|-vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|-vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|+vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|-vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|+d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|+d1_uptrend|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|+d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|-d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|-d1_uptrend|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|-d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
