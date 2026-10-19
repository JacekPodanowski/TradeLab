# JOB auto-regime-keltner_breakout-v12 | filter | keltner_breakout@v12 | 2026-10-19 07:53 UTC | 180 runs in 2836s
Q: Does keltner_breakout@v12 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | 5Y | 909 | +184.0 | +0.202 ±0.096 | +3.20 | screen ✓ |
| keltner_breakout@v12 | base | 10Y | 1620 | +252.5 | +0.156 ±0.069 | +3.31 | screen ✓ |
| keltner_breakout@v12 | +vol_calm | 5Y | 237 | +43.2 | +0.182 ±0.189 | +1.53 | screen ✓ |
| keltner_breakout@v12 | +vol_calm | 10Y | 449 | +83.7 | +0.186 ±0.133 | +2.20 | screen ✓ |
| keltner_breakout@v12 | -vol_calm | 5Y | 741 | +148.9 | +0.201 ±0.105 | +2.93 | screen ✓ |
| keltner_breakout@v12 | -vol_calm | 10Y | 1300 | +175.5 | +0.135 ±0.076 | +2.64 | screen ✓ |
| keltner_breakout@v12 | +vol_expanding | 5Y | 353 | +72.9 | +0.206 ±0.149 | +2.13 | screen ✓ |
| keltner_breakout@v12 | +vol_expanding | 10Y | 625 | +58.2 | +0.093 ±0.105 | +1.32 | screen ✓ |
| keltner_breakout@v12 | -vol_expanding | 5Y | 636 | +114.0 | +0.179 ±0.115 | +2.47 | screen ✓ |
| keltner_breakout@v12 | -vol_expanding | 10Y | 1138 | +178.2 | +0.157 ±0.084 | +2.89 | screen ✓ |
| keltner_breakout@v12 | +d1_uptrend | 5Y | 865 | +167.2 | +0.193 ±0.098 | +3.00 | screen ✓ |
| keltner_breakout@v12 | +d1_uptrend | 10Y | 1542 | +218.7 | +0.142 ±0.071 | +2.94 | screen ✓ |
| keltner_breakout@v12 | -d1_uptrend | 5Y | 52 | +20.2 | +0.389 | +1.45 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | 10Y | 88 | +37.0 | +0.420 ±0.311 | +2.14 | n<100 screen ✓ |
| keltner_breakout@v12 | +d1_mom12_with | 5Y | 909 | +184.0 | +0.202 ±0.096 | +3.20 | screen ✓ |
| keltner_breakout@v12 | +d1_mom12_with | 10Y | 1620 | +252.5 | +0.156 ±0.069 | +3.31 | screen ✓ |
| keltner_breakout@v12 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | BTCUSD | H1 | 5Y | 100 | +36.0 | +0.360 ±0.411 | 1.669 | 9.7 |  |
| keltner_breakout@v12 | base | BTCUSD | H1 | 10Y | 174 | +63.3 | +0.364 ±0.293 | 1.686 | 11.1 | ! |
| keltner_breakout@v12 | base | BTCUSD | H4 | 5Y | 36 | +41.4 | +1.151 ±0.708 | 3.691 | 3.6 | n<100 |
| keltner_breakout@v12 | base | BTCUSD | H4 | 10Y | 80 | +60.8 | +0.759 ±0.426 | 2.605 | 4.5 | n<100 ! |
| keltner_breakout@v12 | base | XAUUSD | H1 | 5Y | 177 | +17.6 | +0.099 ±0.179 | 1.197 | 26.1 |  |
| keltner_breakout@v12 | base | XAUUSD | H1 | 10Y | 261 | +30.6 | +0.117 ±0.160 | 1.225 | 26.1 |  |
| keltner_breakout@v12 | base | XAUUSD | H4 | 5Y | 85 | +4.9 | +0.058 ±0.216 | 1.142 | 10.3 | n<100 |
| keltner_breakout@v12 | base | XAUUSD | H4 | 10Y | 118 | +17.5 | +0.148 ±0.219 | 1.345 | 10.3 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 5Y | 178 | +24.8 | +0.139 ±0.216 | 1.259 | 13.8 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 10Y | 358 | +38.6 | +0.108 ±0.140 | 1.207 | 16.3 |  |
| keltner_breakout@v12 | base | NAS100 | H4 | 5Y | 71 | +11.5 | +0.162 ±0.240 | 1.407 | 7.8 | n<100 |
| keltner_breakout@v12 | base | NAS100 | H4 | 10Y | 135 | +15.9 | +0.118 ±0.168 | 1.286 | 7.8 |  |
| keltner_breakout@v12 | base | XTIUSD | H1 | 5Y | 50 | +7.8 | +0.155 ±0.331 | 1.368 | 6.8 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H1 | 10Y | 131 | -13.4 | -0.102 ±0.183 | 0.807 | 25.3 | ! |
| keltner_breakout@v12 | base | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v12 | base | GER40 | H1 | 5Y | 137 | +25.6 | +0.187 ±0.251 | 1.379 | 12.3 |  |
| keltner_breakout@v12 | base | GER40 | H1 | 10Y | 227 | +28.0 | +0.123 ±0.189 | 1.229 | 18.5 |  |
| keltner_breakout@v12 | base | GER40 | H4 | 5Y | 57 | +5.0 | +0.088 ±0.319 | 1.17 | 6.0 | n<100 |
| keltner_breakout@v12 | base | GER40 | H4 | 10Y | 85 | +13.7 | +0.162 ±0.259 | 1.336 | 10.3 | n<100 |
| keltner_breakout@v12 | +vol_calm | BTCUSD | H1 | 5Y | 15 | +6.6 | +0.442 ±1.195 | 1.652 | 3.5 | n<100 |
| keltner_breakout@v12 | +vol_calm | BTCUSD | H1 | 10Y | 29 | +13.1 | +0.450 ±0.682 | 1.894 | 4.6 | n<100 ! |
| keltner_breakout@v12 | +vol_calm | BTCUSD | H4 | 5Y | 6 | +9.2 | +1.537 ±1.896 | 6.354 | 0.8 | n<100 |
| keltner_breakout@v12 | +vol_calm | BTCUSD | H4 | 10Y | 15 | +10.1 | +0.671 ±0.925 | 2.597 | 3.9 | n<100 ! |
| keltner_breakout@v12 | +vol_calm | XAUUSD | H1 | 5Y | 33 | +6.7 | +0.202 ±0.509 | 1.355 | 13.1 | n<100 |
| keltner_breakout@v12 | +vol_calm | XAUUSD | H1 | 10Y | 47 | +18.8 | +0.400 ±0.457 | 1.78 | 14.2 | n<100 |
| keltner_breakout@v12 | +vol_calm | XAUUSD | H4 | 5Y | 10 | -0.3 | -0.028 ±0.571 | 0.936 | 4.3 | n<100 |
| keltner_breakout@v12 | +vol_calm | XAUUSD | H4 | 10Y | 19 | +13.7 | +0.720 ±0.857 | 2.674 | 4.3 | n<100 |
| keltner_breakout@v12 | +vol_calm | NAS100 | H1 | 5Y | 57 | +12.4 | +0.218 ±0.410 | 1.404 | 8.2 | n<100 |
| keltner_breakout@v12 | +vol_calm | NAS100 | H1 | 10Y | 132 | +10.8 | +0.082 ±0.237 | 1.145 | 13.2 |  |
| keltner_breakout@v12 | +vol_calm | NAS100 | H4 | 5Y | 33 | -6.1 | -0.185 ±0.316 | 0.666 | 8.9 | n<100 |
| keltner_breakout@v12 | +vol_calm | NAS100 | H4 | 10Y | 66 | -4.7 | -0.072 ±0.220 | 0.854 | 8.9 | n<100 |
| keltner_breakout@v12 | +vol_calm | XTIUSD | H1 | 5Y | 14 | +0.9 | +0.067 ±0.627 | 1.161 | 3.1 | n<100 |
| keltner_breakout@v12 | +vol_calm | XTIUSD | H1 | 10Y | 31 | -9.1 | -0.294 ±0.331 | 0.498 | 12.0 | n<100 ! |
| keltner_breakout@v12 | +vol_calm | XTIUSD | H4 | 5Y | 5 | -2.2 | -0.441 ±0.916 | 0.447 | 4.0 | n<100 |
| keltner_breakout@v12 | +vol_calm | XTIUSD | H4 | 10Y | 12 | -7.8 | -0.652 ±0.429 | 0.236 | 9.6 | n<100 ! |
| keltner_breakout@v12 | +vol_calm | GER40 | H1 | 5Y | 38 | +9.0 | +0.236 ±0.480 | 1.461 | 7.2 | n<100 |
| keltner_breakout@v12 | +vol_calm | GER40 | H1 | 10Y | 61 | +24.8 | +0.406 ±0.409 | 1.807 | 7.2 | n<100 |
| keltner_breakout@v12 | +vol_calm | GER40 | H4 | 5Y | 26 | +6.9 | +0.266 ±0.521 | 1.609 | 4.9 | n<100 |
| keltner_breakout@v12 | +vol_calm | GER40 | H4 | 10Y | 37 | +14.1 | +0.382 ±0.462 | 1.856 | 6.5 | n<100 |
| keltner_breakout@v12 | -vol_calm | BTCUSD | H1 | 5Y | 90 | +33.1 | +0.367 ±0.422 | 1.718 | 8.6 | n<100 |
| keltner_breakout@v12 | -vol_calm | BTCUSD | H1 | 10Y | 157 | +52.0 | +0.331 ±0.306 | 1.614 | 11.7 | ! |
| keltner_breakout@v12 | -vol_calm | BTCUSD | H4 | 5Y | 30 | +32.2 | +1.074 ±0.774 | 3.356 | 3.0 | n<100 |
| keltner_breakout@v12 | -vol_calm | BTCUSD | H4 | 10Y | 66 | +50.2 | +0.761 ±0.476 | 2.567 | 4.4 | n<100 ! |
| keltner_breakout@v12 | -vol_calm | XAUUSD | H1 | 5Y | 157 | +13.2 | +0.084 ±0.180 | 1.174 | 21.3 |  |
| keltner_breakout@v12 | -vol_calm | XAUUSD | H1 | 10Y | 232 | +13.9 | +0.060 ±0.159 | 1.115 | 21.3 |  |
| keltner_breakout@v12 | -vol_calm | XAUUSD | H4 | 5Y | 76 | +4.2 | +0.055 ±0.232 | 1.133 | 10.0 | n<100 |
| keltner_breakout@v12 | -vol_calm | XAUUSD | H4 | 10Y | 103 | +9.1 | +0.089 ±0.205 | 1.21 | 10.4 |  |
| keltner_breakout@v12 | -vol_calm | NAS100 | H1 | 5Y | 139 | +11.0 | +0.079 ±0.231 | 1.145 | 15.9 |  |
| keltner_breakout@v12 | -vol_calm | NAS100 | H1 | 10Y | 264 | +25.0 | +0.095 ±0.159 | 1.187 | 15.9 |  |
| keltner_breakout@v12 | -vol_calm | NAS100 | H4 | 5Y | 43 | +20.1 | +0.468 ±0.313 | 2.826 | 5.9 | n<100 |
| keltner_breakout@v12 | -vol_calm | NAS100 | H4 | 10Y | 82 | +21.5 | +0.262 ±0.221 | 1.777 | 6.6 | n<100 |
| keltner_breakout@v12 | -vol_calm | XTIUSD | H1 | 5Y | 43 | +3.2 | +0.075 ±0.342 | 1.166 | 6.8 | n<100 |
| keltner_breakout@v12 | -vol_calm | XTIUSD | H1 | 10Y | 112 | -13.2 | -0.118 ±0.198 | 0.784 | 19.1 | ! |
| keltner_breakout@v12 | -vol_calm | XTIUSD | H4 | 5Y | 13 | +11.6 | +0.893 ±1.361 | 3.381 | 3.1 | n<100 |
| keltner_breakout@v12 | -vol_calm | XTIUSD | H4 | 10Y | 40 | +4.3 | +0.109 ±0.497 | 1.214 | 8.4 | n<100 ! |
| keltner_breakout@v12 | -vol_calm | GER40 | H1 | 5Y | 111 | +15.3 | +0.138 ±0.285 | 1.268 | 14.5 |  |
| keltner_breakout@v12 | -vol_calm | GER40 | H1 | 10Y | 184 | +6.0 | +0.033 ±0.204 | 1.058 | 20.2 |  |
| keltner_breakout@v12 | -vol_calm | GER40 | H4 | 5Y | 39 | +5.0 | +0.128 ±0.356 | 1.258 | 4.2 | n<100 |
| keltner_breakout@v12 | -vol_calm | GER40 | H4 | 10Y | 60 | +6.6 | +0.110 ±0.256 | 1.249 | 6.3 | n<100 |
| keltner_breakout@v12 | +vol_expanding | BTCUSD | H1 | 5Y | 57 | +32.5 | +0.570 ±0.484 | 2.227 | 7.0 | n<100 |
| keltner_breakout@v12 | +vol_expanding | BTCUSD | H1 | 10Y | 97 | +29.8 | +0.307 ±0.331 | 1.57 | 10.3 | n<100 ! |
| keltner_breakout@v12 | +vol_expanding | BTCUSD | H4 | 5Y | 17 | +7.8 | +0.457 ±0.755 | 2.003 | 3.2 | n<100 |
| keltner_breakout@v12 | +vol_expanding | BTCUSD | H4 | 10Y | 39 | +7.7 | +0.198 ±0.454 | 1.388 | 5.2 | n<100 ! |
| keltner_breakout@v12 | +vol_expanding | XAUUSD | H1 | 5Y | 93 | +1.3 | +0.014 ±0.226 | 1.029 | 10.6 | n<100 |
| keltner_breakout@v12 | +vol_expanding | XAUUSD | H1 | 10Y | 135 | +9.1 | +0.068 ±0.207 | 1.137 | 10.6 |  |
| keltner_breakout@v12 | +vol_expanding | XAUUSD | H4 | 5Y | 35 | +10.6 | +0.303 ±0.354 | 2.029 | 4.1 | n<100 |
| keltner_breakout@v12 | +vol_expanding | XAUUSD | H4 | 10Y | 53 | +10.5 | +0.199 ±0.283 | 1.54 | 6.9 | n<100 |
| keltner_breakout@v12 | +vol_expanding | NAS100 | H1 | 5Y | 70 | +10.7 | +0.153 ±0.318 | 1.299 | 6.5 | n<100 |
| keltner_breakout@v12 | +vol_expanding | NAS100 | H1 | 10Y | 125 | +7.4 | +0.059 ±0.236 | 1.109 | 20.0 |  |
| keltner_breakout@v12 | +vol_expanding | NAS100 | H4 | 5Y | 10 | +4.1 | +0.412 ±0.243 | 9.314 | 0.4 | n<100 |
| keltner_breakout@v12 | +vol_expanding | NAS100 | H4 | 10Y | 25 | +4.4 | +0.176 ±0.330 | 1.678 | 4.6 | n<100 |
| keltner_breakout@v12 | +vol_expanding | XTIUSD | H1 | 5Y | 18 | -4.2 | -0.233 ±0.415 | 0.545 | 7.4 | n<100 |
| keltner_breakout@v12 | +vol_expanding | XTIUSD | H1 | 10Y | 57 | -10.7 | -0.187 ±0.247 | 0.65 | 13.9 | n<100 ! |
| keltner_breakout@v12 | +vol_expanding | XTIUSD | H4 | 5Y | 3 | +9.8 | +3.266 ±5.656 | 10.596 | 1.0 | n<100 |
| keltner_breakout@v12 | +vol_expanding | XTIUSD | H4 | 10Y | 15 | +3.5 | +0.237 ±1.216 | 1.357 | 7.3 | n<100 ! |
| keltner_breakout@v12 | +vol_expanding | GER40 | H1 | 5Y | 44 | +6.4 | +0.145 ±0.448 | 1.308 | 10.1 | n<100 |
| keltner_breakout@v12 | +vol_expanding | GER40 | H1 | 10Y | 65 | +2.6 | +0.041 ±0.354 | 1.075 | 10.1 | n<100 |
| keltner_breakout@v12 | +vol_expanding | GER40 | H4 | 5Y | 6 | -6.1 | -1.023 ±0.015 | 0.0 | 6.1 | n<100 |
| keltner_breakout@v12 | +vol_expanding | GER40 | H4 | 10Y | 14 | -6.3 | -0.448 ±0.393 | 0.317 | 9.0 | n<100 |
| keltner_breakout@v12 | -vol_expanding | BTCUSD | H1 | 5Y | 54 | +6.5 | +0.121 ±0.594 | 1.193 | 15.2 | n<100 |
| keltner_breakout@v12 | -vol_expanding | BTCUSD | H1 | 10Y | 100 | +37.3 | +0.373 ±0.424 | 1.689 | 19.7 | ! |
| keltner_breakout@v12 | -vol_expanding | BTCUSD | H4 | 5Y | 22 | +36.9 | +1.676 ±0.986 | 5.551 | 2.5 | n<100 |
| keltner_breakout@v12 | -vol_expanding | BTCUSD | H4 | 10Y | 48 | +56.9 | +1.184 ±0.602 | 3.827 | 2.6 | n<100 ! |
| keltner_breakout@v12 | -vol_expanding | XAUUSD | H1 | 5Y | 110 | +7.4 | +0.067 ±0.230 | 1.125 | 29.7 |  |
| keltner_breakout@v12 | -vol_expanding | XAUUSD | H1 | 10Y | 161 | +10.1 | +0.063 ±0.204 | 1.112 | 30.9 |  |
| keltner_breakout@v12 | -vol_expanding | XAUUSD | H4 | 5Y | 52 | -5.8 | -0.112 ±0.261 | 0.77 | 15.3 | n<100 |
| keltner_breakout@v12 | -vol_expanding | XAUUSD | H4 | 10Y | 71 | +6.3 | +0.089 ±0.303 | 1.184 | 15.3 | n<100 |
| keltner_breakout@v12 | -vol_expanding | NAS100 | H1 | 5Y | 128 | +22.2 | +0.173 ±0.264 | 1.325 | 13.6 |  |
| keltner_breakout@v12 | -vol_expanding | NAS100 | H1 | 10Y | 271 | +29.4 | +0.108 ±0.163 | 1.205 | 13.6 |  |
| keltner_breakout@v12 | -vol_expanding | NAS100 | H4 | 5Y | 62 | +7.6 | +0.123 ±0.272 | 1.274 | 7.8 | n<100 |
| keltner_breakout@v12 | -vol_expanding | NAS100 | H4 | 10Y | 113 | +10.9 | +0.096 ±0.189 | 1.216 | 7.8 |  |
| keltner_breakout@v12 | -vol_expanding | XTIUSD | H1 | 5Y | 36 | +8.9 | +0.247 ±0.415 | 1.596 | 5.2 | n<100 |
| keltner_breakout@v12 | -vol_expanding | XTIUSD | H1 | 10Y | 87 | -8.5 | -0.097 ±0.231 | 0.821 | 23.3 | n<100 ! |
| keltner_breakout@v12 | -vol_expanding | XTIUSD | H4 | 5Y | 15 | -0.4 | -0.027 ±0.524 | 0.949 | 4.1 | n<100 |
| keltner_breakout@v12 | -vol_expanding | XTIUSD | H4 | 10Y | 37 | -7.0 | -0.189 ±0.286 | 0.659 | 10.7 | n<100 ! |
| keltner_breakout@v12 | -vol_expanding | GER40 | H1 | 5Y | 106 | +19.5 | +0.184 ±0.288 | 1.355 | 9.8 |  |
| keltner_breakout@v12 | -vol_expanding | GER40 | H1 | 10Y | 177 | +24.9 | +0.141 ±0.215 | 1.258 | 12.4 |  |
| keltner_breakout@v12 | -vol_expanding | GER40 | H4 | 5Y | 51 | +11.2 | +0.219 ±0.345 | 1.475 | 5.0 | n<100 |
| keltner_breakout@v12 | -vol_expanding | GER40 | H4 | 10Y | 73 | +18.0 | +0.246 ±0.290 | 1.532 | 9.7 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | BTCUSD | H1 | 5Y | 90 | +40.2 | +0.447 ±0.452 | 1.838 | 9.9 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | BTCUSD | H1 | 10Y | 152 | +56.6 | +0.372 ±0.325 | 1.685 | 9.9 | ! |
| keltner_breakout@v12 | +d1_uptrend | BTCUSD | H4 | 5Y | 35 | +37.1 | +1.060 ±0.685 | 3.359 | 3.6 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | BTCUSD | H4 | 10Y | 71 | +53.2 | +0.750 ±0.451 | 2.538 | 4.1 | n<100 ! |
| keltner_breakout@v12 | +d1_uptrend | XAUUSD | H1 | 5Y | 167 | +19.6 | +0.118 ±0.184 | 1.241 | 24.6 |  |
| keltner_breakout@v12 | +d1_uptrend | XAUUSD | H1 | 10Y | 250 | +33.7 | +0.135 ±0.164 | 1.265 | 24.6 |  |
| keltner_breakout@v12 | +d1_uptrend | XAUUSD | H4 | 5Y | 82 | +1.1 | +0.013 ±0.207 | 1.033 | 13.0 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | XAUUSD | H4 | 10Y | 115 | +13.7 | +0.119 ±0.217 | 1.275 | 14.1 |  |
| keltner_breakout@v12 | +d1_uptrend | NAS100 | H1 | 5Y | 172 | +23.7 | +0.138 ±0.223 | 1.252 | 13.7 |  |
| keltner_breakout@v12 | +d1_uptrend | NAS100 | H1 | 10Y | 348 | +31.5 | +0.091 ±0.143 | 1.17 | 21.5 |  |
| keltner_breakout@v12 | +d1_uptrend | NAS100 | H4 | 5Y | 70 | +11.4 | +0.163 ±0.244 | 1.404 | 7.8 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | NAS100 | H4 | 10Y | 130 | +17.0 | +0.131 ±0.174 | 1.318 | 7.8 |  |
| keltner_breakout@v12 | +d1_uptrend | XTIUSD | H1 | 5Y | 40 | +2.2 | +0.056 ±0.345 | 1.133 | 6.5 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | XTIUSD | H1 | 10Y | 121 | -21.9 | -0.181 ±0.177 | 0.666 | 28.3 | ! |
| keltner_breakout@v12 | +d1_uptrend | XTIUSD | H4 | 5Y | 15 | +7.7 | +0.513 ±1.227 | 1.91 | 5.5 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | XTIUSD | H4 | 10Y | 48 | -4.1 | -0.086 ±0.427 | 0.858 | 17.3 | n<100 ! |
| keltner_breakout@v12 | +d1_uptrend | GER40 | H1 | 5Y | 138 | +21.9 | +0.159 ±0.242 | 1.319 | 12.3 |  |
| keltner_breakout@v12 | +d1_uptrend | GER40 | H1 | 10Y | 223 | +28.1 | +0.126 ±0.188 | 1.235 | 14.7 |  |
| keltner_breakout@v12 | +d1_uptrend | GER40 | H4 | 5Y | 56 | +2.2 | +0.039 ±0.309 | 1.075 | 6.0 | n<100 |
| keltner_breakout@v12 | +d1_uptrend | GER40 | H4 | 10Y | 84 | +10.9 | +0.130 ±0.254 | 1.269 | 10.0 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | BTCUSD | H1 | 5Y | 11 | -5.3 | -0.480 ±0.409 | 0.214 | 5.3 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | BTCUSD | H1 | 10Y | 23 | +5.7 | +0.246 ±0.569 | 1.535 | 5.3 | n<100 ! |
| keltner_breakout@v12 | -d1_uptrend | BTCUSD | H4 | 5Y | 3 | +5.9 | +1.959 ±3.787 | 9.575 | 0.7 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | BTCUSD | H4 | 10Y | 12 | +8.9 | +0.742 ±1.079 | 3.018 | 2.4 | n<100 ! |
| keltner_breakout@v12 | -d1_uptrend | XAUUSD | H1 | 5Y | 10 | -2.1 | -0.206 ±0.834 | 0.731 | 3.3 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | XAUUSD | H1 | 10Y | 11 | -3.1 | -0.283 ±0.765 | 0.641 | 3.9 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | XAUUSD | H4 | 5Y | 4 | +5.1 | +1.287 ±1.729 | 6.08 | 1.0 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | XAUUSD | H4 | 10Y | 4 | +5.1 | +1.287 ±1.729 | 6.08 | 1.0 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | NAS100 | H1 | 5Y | 7 | +0.0 | +0.003 ±0.509 | 1.01 | 1.2 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | NAS100 | H1 | 10Y | 11 | +6.1 | +0.554 ±0.662 | 3.688 | 1.2 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | NAS100 | H4 | 5Y | 1 | +0.1 | +0.084 | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | NAS100 | H4 | 10Y | 5 | -1.1 | -0.221 ±0.583 | 0.482 | 2.1 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | XTIUSD | H1 | 5Y | 10 | +5.5 | +0.553 ±0.926 | 2.28 | 2.7 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | XTIUSD | H1 | 10Y | 11 | +8.3 | +0.754 ±0.900 | 2.919 | 2.7 | n<100 ! |
| keltner_breakout@v12 | -d1_uptrend | XTIUSD | H4 | 5Y | 3 | +1.7 | +0.569 ±1.061 | 5.127 | 0.4 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | XTIUSD | H4 | 10Y | 3 | +1.7 | +0.569 ±1.061 | 5.127 | 0.4 | n<100 ! |
| keltner_breakout@v12 | -d1_uptrend | GER40 | H1 | 5Y | 1 | +6.1 | +6.103 | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | GER40 | H1 | 10Y | 6 | +2.3 | +0.383 ±1.912 | 1.567 | 3.8 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | GER40 | H4 | 5Y | 2 | +3.1 | +1.547 ±3.098 | 10.203 | 0.3 | n<100 |
| keltner_breakout@v12 | -d1_uptrend | GER40 | H4 | 10Y | 2 | +3.1 | +1.547 ±3.098 | 10.203 | 0.3 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | BTCUSD | H1 | 5Y | 100 | +36.0 | +0.360 ±0.411 | 1.669 | 9.7 |  |
| keltner_breakout@v12 | +d1_mom12_with | BTCUSD | H1 | 10Y | 174 | +63.3 | +0.364 ±0.293 | 1.686 | 11.1 | ! |
| keltner_breakout@v12 | +d1_mom12_with | BTCUSD | H4 | 5Y | 36 | +41.4 | +1.151 ±0.708 | 3.691 | 3.6 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | BTCUSD | H4 | 10Y | 80 | +60.8 | +0.759 ±0.426 | 2.605 | 4.5 | n<100 ! |
| keltner_breakout@v12 | +d1_mom12_with | XAUUSD | H1 | 5Y | 177 | +17.6 | +0.099 ±0.179 | 1.197 | 26.1 |  |
| keltner_breakout@v12 | +d1_mom12_with | XAUUSD | H1 | 10Y | 261 | +30.6 | +0.117 ±0.160 | 1.225 | 26.1 |  |
| keltner_breakout@v12 | +d1_mom12_with | XAUUSD | H4 | 5Y | 85 | +4.9 | +0.058 ±0.216 | 1.142 | 10.3 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | XAUUSD | H4 | 10Y | 118 | +17.5 | +0.148 ±0.219 | 1.345 | 10.3 |  |
| keltner_breakout@v12 | +d1_mom12_with | NAS100 | H1 | 5Y | 178 | +24.8 | +0.139 ±0.216 | 1.259 | 13.8 |  |
| keltner_breakout@v12 | +d1_mom12_with | NAS100 | H1 | 10Y | 358 | +38.6 | +0.108 ±0.140 | 1.207 | 16.3 |  |
| keltner_breakout@v12 | +d1_mom12_with | NAS100 | H4 | 5Y | 71 | +11.5 | +0.162 ±0.240 | 1.407 | 7.8 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | NAS100 | H4 | 10Y | 135 | +15.9 | +0.118 ±0.168 | 1.286 | 7.8 |  |
| keltner_breakout@v12 | +d1_mom12_with | XTIUSD | H1 | 5Y | 50 | +7.8 | +0.155 ±0.331 | 1.368 | 6.8 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | XTIUSD | H1 | 10Y | 131 | -13.4 | -0.102 ±0.183 | 0.807 | 25.3 | ! |
| keltner_breakout@v12 | +d1_mom12_with | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v12 | +d1_mom12_with | GER40 | H1 | 5Y | 137 | +25.6 | +0.187 ±0.251 | 1.379 | 12.3 |  |
| keltner_breakout@v12 | +d1_mom12_with | GER40 | H1 | 10Y | 227 | +28.0 | +0.123 ±0.189 | 1.229 | 18.5 |  |
| keltner_breakout@v12 | +d1_mom12_with | GER40 | H4 | 5Y | 57 | +5.0 | +0.088 ±0.319 | 1.17 | 6.0 | n<100 |
| keltner_breakout@v12 | +d1_mom12_with | GER40 | H4 | 10Y | 85 | +13.7 | +0.162 ±0.259 | 1.336 | 10.3 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | BTCUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | BTCUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_breakout@v12 | -d1_mom12_with | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | BTCUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_breakout@v12 | -d1_mom12_with | XAUUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | XAUUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | NAS100 | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | NAS100 | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | XTIUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | XTIUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_breakout@v12 | -d1_mom12_with | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | XTIUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_breakout@v12 | -d1_mom12_with | GER40 | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | GER40 | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -d1_mom12_with | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |

Data warnings:
- keltner_breakout@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+d1_uptrend|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-d1_uptrend|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+d1_mom12_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+d1_mom12_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-d1_mom12_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-d1_mom12_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
