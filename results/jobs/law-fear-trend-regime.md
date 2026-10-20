# JOB law-fear-trend-regime | filter | supertrend_ema200_trend@v13, keltner_breakout@v13, index_orb@v5 | 2026-10-20 04:33 UTC | 150 runs in 607s
Q: Do supertrend v13, keltner v13 and the NAS100 open earn more on entries taken while CNN's Fear & Greed Index is under 40 than when it is 50 or higher?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | 3Y | 436 | +130.0 | +0.298 ±0.127 | +3.70 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 5Y | 555 | +139.3 | +0.251 ±0.108 | +3.65 | screen ✓ |
| supertrend_ema200_trend@v13 | +fear40 | 3Y | 106 | +48.2 | +0.455 ±0.290 | +2.46 | screen ✓ |
| supertrend_ema200_trend@v13 | +fear40 | 5Y | 157 | +45.2 | +0.288 ±0.210 | +2.12 | screen ✓ |
| supertrend_ema200_trend@v13 | -fear40 | 3Y | 330 | +81.7 | +0.248 ±0.140 | +2.80 | screen ✓ |
| supertrend_ema200_trend@v13 | -fear40 | 5Y | 398 | +94.1 | +0.236 ±0.126 | +2.96 | screen ✓ |
| supertrend_ema200_trend@v13 | +calm50 | 3Y | 252 | +62.1 | +0.246 ±0.154 | +2.57 | screen ✓ |
| supertrend_ema200_trend@v13 | +calm50 | 5Y | 291 | +69.5 | +0.239 ±0.147 | +2.62 | screen ✓ |
| supertrend_ema200_trend@v13 | -calm50 | 3Y | 184 | +67.9 | +0.369 ±0.215 | +2.70 | screen ✓ |
| supertrend_ema200_trend@v13 | -calm50 | 5Y | 264 | +69.7 | +0.264 ±0.160 | +2.57 | screen ✓ |
| keltner_breakout@v13 | base | 3Y | 837 | +188.2 | +0.225 ±0.104 | +3.24 | screen ✓ |
| keltner_breakout@v13 | base | 5Y | 1025 | +205.4 | +0.200 ±0.090 | +3.31 | screen ✓ |
| keltner_breakout@v13 | +fear40 | 3Y | 215 | +61.2 | +0.284 | +1.96 |  |
| keltner_breakout@v13 | +fear40 | 5Y | 308 | +81.1 | +0.263 ±0.162 | +2.32 | screen ✓ |
| keltner_breakout@v13 | -fear40 | 3Y | 639 | +121.0 | +0.189 | +2.47 |  |
| keltner_breakout@v13 | -fear40 | 5Y | 737 | +118.8 | +0.161 | +2.31 |  |
| keltner_breakout@v13 | +calm50 | 3Y | 492 | +84.1 | +0.171 ±0.138 | +1.99 | screen ✓ |
| keltner_breakout@v13 | +calm50 | 5Y | 539 | +89.1 | +0.165 ±0.130 | +2.02 | screen ✓ |
| keltner_breakout@v13 | -calm50 | 3Y | 359 | +101.5 | +0.283 ±0.152 | +2.51 | screen ✓ |
| keltner_breakout@v13 | -calm50 | 5Y | 503 | +116.3 | +0.231 ±0.122 | +2.62 | screen ✓ |
| index_orb@v5 | base | 3Y | 428 | +66.4 | +0.155 ±0.171 | +1.50 | screen ✓ |
| index_orb@v5 | base | 5Y | 628 | +120.3 | +0.192 ±0.143 | +2.19 | screen ✓ |
| index_orb@v5 | +fear40 | 3Y | 111 | -0.7 | -0.006 ±0.348 | -0.03 |  |
| index_orb@v5 | +fear40 | 5Y | 206 | +23.4 | +0.113 ±0.251 | +0.74 |  |
| index_orb@v5 | -fear40 | 3Y | 317 | +67.1 | +0.212 ±0.195 | +1.78 | screen ✓ |
| index_orb@v5 | -fear40 | 5Y | 422 | +97.0 | +0.230 ±0.175 | +2.15 | screen ✓ |
| index_orb@v5 | +calm50 | 3Y | 232 | +10.8 | +0.046 ±0.204 | +0.38 |  |
| index_orb@v5 | +calm50 | 5Y | 300 | +7.6 | +0.025 ±0.185 | +0.23 |  |
| index_orb@v5 | -calm50 | 3Y | 196 | +55.6 | +0.284 ±0.283 | +1.64 | screen ✓ |
| index_orb@v5 | -calm50 | 5Y | 328 | +112.7 | +0.344 ±0.216 | +2.60 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 3Y | 153 | +36.9 | +0.241 ±0.230 | 1.609 | 5.6 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 5Y | 221 | +47.8 | +0.216 ±0.182 | 1.557 | 7.9 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 5Y | 104 | +20.6 | +0.198 ±0.274 | 1.521 | 8.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 3Y | 143 | +37.2 | +0.260 ±0.177 | 1.713 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 3Y | 74 | +32.7 | +0.441 ±0.302 | 2.473 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | BTCUSD | H1 | 3Y | 35 | +14.0 | +0.400 ±0.601 | 2.074 | 3.8 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | BTCUSD | H1 | 5Y | 57 | +8.5 | +0.149 ±0.390 | 1.362 | 7.8 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | BTCUSD | H4 | 3Y | 9 | +8.6 | +0.952 ±1.719 | 6.958 | 1.4 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | BTCUSD | H4 | 5Y | 28 | +7.8 | +0.277 ±0.592 | 1.908 | 3.3 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | XAUUSD | H1 | 3Y | 38 | +16.6 | +0.436 ±0.398 | 2.232 | 6.1 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | XAUUSD | H1 | 5Y | 46 | +19.2 | +0.418 ±0.352 | 2.172 | 6.1 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | XAUUSD | H4 | 3Y | 24 | +9.1 | +0.380 ±0.343 | 2.765 | 1.8 | n<100 |
| supertrend_ema200_trend@v13 | +fear40 | XAUUSD | H4 | 5Y | 26 | +9.7 | +0.373 ±0.323 | 2.72 | 2.3 | n<100 |
| supertrend_ema200_trend@v13 | -fear40 | BTCUSD | H1 | 3Y | 118 | +22.9 | +0.194 ±0.241 | 1.481 | 7.5 |  |
| supertrend_ema200_trend@v13 | -fear40 | BTCUSD | H1 | 5Y | 164 | +39.3 | +0.239 ±0.205 | 1.631 | 7.5 |  |
| supertrend_ema200_trend@v13 | -fear40 | BTCUSD | H4 | 3Y | 57 | +14.6 | +0.257 ±0.382 | 1.67 | 5.9 | n<100 |
| supertrend_ema200_trend@v13 | -fear40 | BTCUSD | H4 | 5Y | 76 | +12.9 | +0.169 ±0.308 | 1.415 | 7.9 | n<100 |
| supertrend_ema200_trend@v13 | -fear40 | XAUUSD | H1 | 3Y | 105 | +20.7 | +0.197 ±0.194 | 1.533 | 4.7 |  |
| supertrend_ema200_trend@v13 | -fear40 | XAUUSD | H1 | 5Y | 106 | +19.7 | +0.185 ±0.193 | 1.494 | 4.7 |  |
| supertrend_ema200_trend@v13 | -fear40 | XAUUSD | H4 | 3Y | 50 | +23.5 | +0.471 ±0.418 | 2.384 | 4.5 | n<100 |
| supertrend_ema200_trend@v13 | -fear40 | XAUUSD | H4 | 5Y | 52 | +22.3 | +0.430 ±0.405 | 2.227 | 4.5 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | BTCUSD | H1 | 3Y | 94 | +20.6 | +0.219 ±0.282 | 1.55 | 5.3 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | BTCUSD | H1 | 5Y | 123 | +33.2 | +0.270 ±0.257 | 1.681 | 5.4 |  |
| supertrend_ema200_trend@v13 | +calm50 | BTCUSD | H4 | 3Y | 45 | +10.1 | +0.225 ±0.357 | 1.608 | 4.9 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | BTCUSD | H4 | 5Y | 54 | +5.3 | +0.098 ±0.308 | 1.237 | 9.7 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | XAUUSD | H1 | 3Y | 82 | +13.0 | +0.159 ±0.201 | 1.436 | 3.7 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | XAUUSD | H1 | 5Y | 82 | +13.0 | +0.159 ±0.201 | 1.436 | 3.7 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | XAUUSD | H4 | 3Y | 31 | +18.4 | +0.594 ±0.535 | 2.855 | 2.5 | n<100 |
| supertrend_ema200_trend@v13 | +calm50 | XAUUSD | H4 | 5Y | 32 | +18.0 | +0.562 ±0.520 | 2.743 | 2.9 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | BTCUSD | H1 | 3Y | 59 | +16.3 | +0.277 ±0.397 | 1.704 | 4.1 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | BTCUSD | H1 | 5Y | 98 | +14.6 | +0.148 ±0.255 | 1.394 | 8.8 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | BTCUSD | H4 | 3Y | 21 | +13.1 | +0.623 ±1.011 | 2.972 | 3.7 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | BTCUSD | H4 | 5Y | 50 | +15.3 | +0.306 ±0.465 | 1.894 | 3.7 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | XAUUSD | H1 | 3Y | 61 | +24.2 | +0.397 ±0.316 | 2.085 | 6.2 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | XAUUSD | H1 | 5Y | 70 | +25.8 | +0.369 ±0.289 | 1.983 | 6.2 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | XAUUSD | H4 | 3Y | 43 | +14.3 | +0.332 ±0.352 | 2.164 | 6.1 | n<100 |
| supertrend_ema200_trend@v13 | -calm50 | XAUUSD | H4 | 5Y | 46 | +14.0 | +0.305 ±0.334 | 2.039 | 6.5 | n<100 |
| keltner_breakout@v13 | base | BTCUSD | H1 | 3Y | 131 | +43.0 | +0.328 ±0.324 | 1.684 | 12.6 |  |
| keltner_breakout@v13 | base | BTCUSD | H1 | 5Y | 157 | +55.2 | +0.352 ±0.288 | 1.732 | 12.6 |  |
| keltner_breakout@v13 | base | BTCUSD | H4 | 3Y | 43 | +32.1 | +0.747 ±0.582 | 2.498 | 3.3 | n<100 |
| keltner_breakout@v13 | base | BTCUSD | H4 | 5Y | 56 | +32.0 | +0.572 ±0.475 | 2.118 | 5.1 | n<100 |
| keltner_breakout@v13 | base | XAUUSD | H1 | 3Y | 174 | +38.5 | +0.221 ±0.201 | 1.487 | 16.0 |  |
| keltner_breakout@v13 | base | XAUUSD | H1 | 5Y | 183 | +33.5 | +0.183 ±0.194 | 1.389 | 16.0 |  |
| keltner_breakout@v13 | base | XAUUSD | H4 | 3Y | 76 | +16.0 | +0.210 ±0.251 | 1.631 | 6.9 | n<100 |
| keltner_breakout@v13 | base | XAUUSD | H4 | 5Y | 79 | +12.9 | +0.164 ±0.245 | 1.456 | 6.9 | n<100 |
| keltner_breakout@v13 | base | NAS100 | H1 | 3Y | 154 | +17.6 | +0.114 ±0.251 | 1.206 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 5Y | 204 | +35.3 | +0.173 ±0.212 | 1.326 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H4 | 3Y | 55 | +6.0 | +0.110 ±0.281 | 1.245 | 9.0 | n<100 |
| keltner_breakout@v13 | base | NAS100 | H4 | 5Y | 71 | +9.2 | +0.130 ±0.238 | 1.318 | 9.0 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v13 | base | GER40 | H1 | 3Y | 143 | +30.2 | +0.211 ±0.268 | 1.403 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H1 | 5Y | 184 | +32.8 | +0.178 ±0.221 | 1.346 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H4 | 3Y | 56 | +6.3 | +0.113 ±0.316 | 1.222 | 7.8 | n<100 |
| keltner_breakout@v13 | base | GER40 | H4 | 5Y | 69 | +3.2 | +0.047 ±0.268 | 1.092 | 7.8 | n<100 |
| keltner_breakout@v13 | +fear40 | BTCUSD | H1 | 3Y | 32 | +3.7 | +0.117 ±0.486 | 1.266 | 7.1 | n<100 |
| keltner_breakout@v13 | +fear40 | BTCUSD | H1 | 5Y | 44 | +18.5 | +0.419 ±0.455 | 2.05 | 7.1 | n<100 |
| keltner_breakout@v13 | +fear40 | BTCUSD | H4 | 3Y | 9 | +11.5 | +1.276 ±1.719 | 3.256 | 3.3 | n<100 |
| keltner_breakout@v13 | +fear40 | BTCUSD | H4 | 5Y | 18 | +15.5 | +0.861 ±0.943 | 2.896 | 3.3 | n<100 |
| keltner_breakout@v13 | +fear40 | XAUUSD | H1 | 3Y | 52 | +24.1 | +0.464 ±0.462 | 2.098 | 10.0 | n<100 |
| keltner_breakout@v13 | +fear40 | XAUUSD | H1 | 5Y | 58 | +22.2 | +0.383 ±0.424 | 1.859 | 10.0 | n<100 |
| keltner_breakout@v13 | +fear40 | XAUUSD | H4 | 3Y | 22 | +8.1 | +0.367 ±0.552 | 2.216 | 4.5 | n<100 |
| keltner_breakout@v13 | +fear40 | XAUUSD | H4 | 5Y | 25 | +5.0 | +0.201 ±0.507 | 1.521 | 4.5 | n<100 |
| keltner_breakout@v13 | +fear40 | NAS100 | H1 | 3Y | 36 | +6.4 | +0.177 ±0.484 | 1.352 | 8.1 | n<100 |
| keltner_breakout@v13 | +fear40 | NAS100 | H1 | 5Y | 58 | +17.9 | +0.308 ±0.381 | 1.646 | 8.1 | n<100 |
| keltner_breakout@v13 | +fear40 | NAS100 | H4 | 3Y | 9 | -0.3 | -0.036 ±0.700 | 0.935 | 2.8 | n<100 |
| keltner_breakout@v13 | +fear40 | NAS100 | H4 | 5Y | 15 | -0.6 | -0.039 ±0.440 | 0.909 | 2.8 | n<100 |
| keltner_breakout@v13 | +fear40 | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v13 | +fear40 | XTIUSD | H1 | 5Y | 11 | -3.7 | -0.339 ±0.301 | 0.229 | 4.1 | n<100 |
| keltner_breakout@v13 | +fear40 | XTIUSD | H4 | 3Y | 1 | -0.4 | -0.378 | 0.0 | 0.4 | n<100 |
| keltner_breakout@v13 | +fear40 | XTIUSD | H4 | 5Y | 3 | -2.4 | -0.800 ±0.347 | 0.0 | 2.4 | n<100 |
| keltner_breakout@v13 | +fear40 | GER40 | H1 | 3Y | 36 | +7.3 | +0.202 ±0.482 | 1.436 | 9.8 | n<100 |
| keltner_breakout@v13 | +fear40 | GER40 | H1 | 5Y | 57 | +8.0 | +0.140 ±0.345 | 1.305 | 9.8 | n<100 |
| keltner_breakout@v13 | +fear40 | GER40 | H4 | 3Y | 15 | +1.6 | +0.104 ±0.664 | 1.182 | 6.1 | n<100 |
| keltner_breakout@v13 | +fear40 | GER40 | H4 | 5Y | 19 | +0.7 | +0.036 ±0.543 | 1.065 | 6.1 | n<100 |
| keltner_breakout@v13 | -fear40 | BTCUSD | H1 | 3Y | 99 | +39.2 | +0.396 ±0.400 | 1.804 | 17.1 | n<100 |
| keltner_breakout@v13 | -fear40 | BTCUSD | H1 | 5Y | 113 | +36.8 | +0.325 ±0.360 | 1.636 | 17.1 |  |
| keltner_breakout@v13 | -fear40 | BTCUSD | H4 | 3Y | 34 | +20.6 | +0.607 ±0.590 | 2.262 | 3.1 | n<100 |
| keltner_breakout@v13 | -fear40 | BTCUSD | H4 | 5Y | 38 | +16.5 | +0.435 ±0.544 | 1.807 | 4.1 | n<100 |
| keltner_breakout@v13 | -fear40 | XAUUSD | H1 | 3Y | 129 | +9.4 | +0.073 ±0.200 | 1.152 | 22.1 |  |
| keltner_breakout@v13 | -fear40 | XAUUSD | H1 | 5Y | 132 | +6.3 | +0.048 ±0.197 | 1.097 | 25.2 |  |
| keltner_breakout@v13 | -fear40 | XAUUSD | H4 | 3Y | 56 | +6.3 | +0.113 ±0.267 | 1.314 | 4.5 | n<100 |
| keltner_breakout@v13 | -fear40 | XAUUSD | H4 | 5Y | 56 | +6.3 | +0.113 ±0.267 | 1.314 | 4.5 | n<100 |
| keltner_breakout@v13 | -fear40 | NAS100 | H1 | 3Y | 120 | +10.6 | +0.089 ±0.289 | 1.156 | 15.9 |  |
| keltner_breakout@v13 | -fear40 | NAS100 | H1 | 5Y | 149 | +18.9 | +0.127 ±0.250 | 1.232 | 15.9 |  |
| keltner_breakout@v13 | -fear40 | NAS100 | H4 | 3Y | 47 | +5.3 | +0.114 ±0.306 | 1.257 | 9.0 | n<100 |
| keltner_breakout@v13 | -fear40 | NAS100 | H4 | 5Y | 57 | +8.8 | +0.154 ±0.276 | 1.372 | 9.0 | n<100 |
| keltner_breakout@v13 | -fear40 | XTIUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -fear40 | XTIUSD | H1 | 5Y | 7 | -2.4 | -0.341 ±0.667 | 0.457 | 3.3 | n<100 |
| keltner_breakout@v13 | -fear40 | XTIUSD | H4 | 3Y | 1 | -0.3 | -0.343 | 0.0 | 0.3 | n<100 |
| keltner_breakout@v13 | -fear40 | XTIUSD | H4 | 5Y | 1 | -0.3 | -0.343 | 0.0 | 0.3 | n<100 |
| keltner_breakout@v13 | -fear40 | GER40 | H1 | 3Y | 110 | +25.7 | +0.233 ±0.314 | 1.439 | 9.1 |  |
| keltner_breakout@v13 | -fear40 | GER40 | H1 | 5Y | 131 | +26.5 | +0.203 ±0.275 | 1.38 | 9.1 |  |
| keltner_breakout@v13 | -fear40 | GER40 | H4 | 3Y | 43 | +4.0 | +0.093 ±0.348 | 1.192 | 6.8 | n<100 |
| keltner_breakout@v13 | -fear40 | GER40 | H4 | 5Y | 53 | +1.3 | +0.025 ±0.295 | 1.051 | 6.8 | n<100 |
| keltner_breakout@v13 | +calm50 | BTCUSD | H1 | 3Y | 76 | +43.1 | +0.567 ±0.506 | 2.146 | 15.4 | n<100 |
| keltner_breakout@v13 | +calm50 | BTCUSD | H1 | 5Y | 81 | +45.7 | +0.564 ±0.485 | 2.124 | 15.4 | n<100 |
| keltner_breakout@v13 | +calm50 | BTCUSD | H4 | 3Y | 29 | +20.1 | +0.692 ±0.683 | 2.341 | 3.1 | n<100 |
| keltner_breakout@v13 | +calm50 | BTCUSD | H4 | 5Y | 32 | +17.0 | +0.531 ±0.635 | 1.941 | 3.1 | n<100 |
| keltner_breakout@v13 | +calm50 | XAUUSD | H1 | 3Y | 100 | +2.7 | +0.027 ±0.207 | 1.056 | 19.3 |  |
| keltner_breakout@v13 | +calm50 | XAUUSD | H1 | 5Y | 100 | +2.7 | +0.027 ±0.207 | 1.056 | 19.3 |  |
| keltner_breakout@v13 | +calm50 | XAUUSD | H4 | 3Y | 43 | +5.2 | +0.122 ±0.311 | 1.353 | 4.2 | n<100 |
| keltner_breakout@v13 | +calm50 | XAUUSD | H4 | 5Y | 43 | +5.2 | +0.122 ±0.311 | 1.353 | 4.2 | n<100 |
| keltner_breakout@v13 | +calm50 | NAS100 | H1 | 3Y | 95 | -16.6 | -0.174 ±0.279 | 0.73 | 19.3 | n<100 |
| keltner_breakout@v13 | +calm50 | NAS100 | H1 | 5Y | 109 | -13.3 | -0.122 ±0.261 | 0.803 | 19.3 |  |
| keltner_breakout@v13 | +calm50 | NAS100 | H4 | 3Y | 33 | -0.3 | -0.009 ±0.372 | 0.981 | 8.2 | n<100 |
| keltner_breakout@v13 | +calm50 | NAS100 | H4 | 5Y | 38 | +3.5 | +0.092 ±0.362 | 1.192 | 8.2 | n<100 |
| keltner_breakout@v13 | +calm50 | XTIUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | +calm50 | XTIUSD | H1 | 5Y | 2 | -2.0 | -1.019 ±0.012 | 0.0 | 2.0 | n<100 |
| keltner_breakout@v13 | +calm50 | XTIUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | +calm50 | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | +calm50 | GER40 | H1 | 3Y | 82 | +25.5 | +0.311 ±0.393 | 1.589 | 7.6 | n<100 |
| keltner_breakout@v13 | +calm50 | GER40 | H1 | 5Y | 93 | +28.4 | +0.305 ±0.356 | 1.587 | 7.6 | n<100 |
| keltner_breakout@v13 | +calm50 | GER40 | H4 | 3Y | 34 | +4.4 | +0.130 ±0.409 | 1.269 | 5.5 | n<100 |
| keltner_breakout@v13 | +calm50 | GER40 | H4 | 5Y | 41 | +2.0 | +0.050 ±0.355 | 1.098 | 5.5 | n<100 |
| keltner_breakout@v13 | -calm50 | BTCUSD | H1 | 3Y | 55 | -0.1 | -0.002 ±0.319 | 0.996 | 9.9 | n<100 |
| keltner_breakout@v13 | -calm50 | BTCUSD | H1 | 5Y | 76 | +9.6 | +0.126 ±0.294 | 1.275 | 9.9 | n<100 |
| keltner_breakout@v13 | -calm50 | BTCUSD | H4 | 3Y | 14 | +12.0 | +0.860 ±1.130 | 2.861 | 2.7 | n<100 |
| keltner_breakout@v13 | -calm50 | BTCUSD | H4 | 5Y | 24 | +15.0 | +0.627 ±0.730 | 2.421 | 3.0 | n<100 |
| keltner_breakout@v13 | -calm50 | XAUUSD | H1 | 3Y | 80 | +33.9 | +0.424 ±0.352 | 2.002 | 6.7 | n<100 |
| keltner_breakout@v13 | -calm50 | XAUUSD | H1 | 5Y | 89 | +28.9 | +0.325 ±0.325 | 1.707 | 8.6 | n<100 |
| keltner_breakout@v13 | -calm50 | XAUUSD | H4 | 3Y | 36 | +9.7 | +0.269 ±0.391 | 1.77 | 3.9 | n<100 |
| keltner_breakout@v13 | -calm50 | XAUUSD | H4 | 5Y | 39 | +6.6 | +0.170 ±0.372 | 1.426 | 5.3 | n<100 |
| keltner_breakout@v13 | -calm50 | NAS100 | H1 | 3Y | 62 | +34.0 | +0.548 ±0.445 | 2.322 | 10.3 | n<100 |
| keltner_breakout@v13 | -calm50 | NAS100 | H1 | 5Y | 100 | +49.5 | +0.495 ±0.322 | 2.134 | 10.3 |  |
| keltner_breakout@v13 | -calm50 | NAS100 | H4 | 3Y | 22 | +6.4 | +0.289 ±0.432 | 1.783 | 3.1 | n<100 |
| keltner_breakout@v13 | -calm50 | NAS100 | H4 | 5Y | 34 | +7.4 | +0.218 ±0.303 | 1.689 | 3.1 | n<100 |
| keltner_breakout@v13 | -calm50 | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v13 | -calm50 | XTIUSD | H1 | 5Y | 16 | -4.1 | -0.255 ±0.328 | 0.433 | 6.2 | n<100 |
| keltner_breakout@v13 | -calm50 | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v13 | -calm50 | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v13 | -calm50 | GER40 | H1 | 3Y | 62 | +4.0 | +0.064 ±0.337 | 1.123 | 10.5 | n<100 |
| keltner_breakout@v13 | -calm50 | GER40 | H1 | 5Y | 92 | +3.7 | +0.040 ±0.259 | 1.079 | 10.5 | n<100 |
| keltner_breakout@v13 | -calm50 | GER40 | H4 | 3Y | 23 | +3.1 | +0.134 ±0.494 | 1.255 | 6.8 | n<100 |
| keltner_breakout@v13 | -calm50 | GER40 | H4 | 5Y | 29 | +2.4 | +0.082 ±0.404 | 1.165 | 6.8 | n<100 |
| index_orb@v5 | base | NAS100 | M5 | 3Y | 428 | +66.4 | +0.155 ±0.171 | 1.222 | 23.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 5Y | 628 | +120.3 | +0.192 ±0.143 | 1.273 | 23.5 |  |
| index_orb@v5 | +fear40 | NAS100 | M5 | 3Y | 111 | -0.7 | -0.006 ±0.348 | 0.992 | 16.2 |  |
| index_orb@v5 | +fear40 | NAS100 | M5 | 5Y | 206 | +23.4 | +0.113 ±0.251 | 1.154 | 16.2 |  |
| index_orb@v5 | -fear40 | NAS100 | M5 | 3Y | 317 | +67.1 | +0.212 ±0.195 | 1.315 | 23.5 |  |
| index_orb@v5 | -fear40 | NAS100 | M5 | 5Y | 422 | +97.0 | +0.230 ±0.175 | 1.335 | 23.5 |  |
| index_orb@v5 | +calm50 | NAS100 | M5 | 3Y | 232 | +10.8 | +0.046 ±0.204 | 1.066 | 23.9 |  |
| index_orb@v5 | +calm50 | NAS100 | M5 | 5Y | 300 | +7.6 | +0.025 ±0.185 | 1.035 | 23.9 |  |
| index_orb@v5 | -calm50 | NAS100 | M5 | 3Y | 196 | +55.6 | +0.284 ±0.283 | 1.407 | 13.7 |  |
| index_orb@v5 | -calm50 | NAS100 | M5 | 5Y | 328 | +112.7 | +0.344 ±0.216 | 1.504 | 13.7 |  |
