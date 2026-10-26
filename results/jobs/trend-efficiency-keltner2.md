# JOB trend-efficiency-keltner2 | filter | keltner_breakout@v13 | 2026-10-26 08:20 UTC | 150 runs in 990s
Q: Does kama's efficiency ratio remove losing breakouts from keltner_breakout v13?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v13 | base | 3Y | 837 | +188.2 | +0.225 ±0.104 | +3.24 | screen ✓ |
| keltner_breakout@v13 | base | 5Y | 1025 | +205.4 | +0.200 ±0.090 | +3.31 | screen ✓ |
| keltner_breakout@v13 | base | 10Y | 1721 | +319.0 | +0.185 ±0.069 | +3.87 | screen ✓ |
| keltner_breakout@v13 | +er03 | 3Y | 824 | +191.8 | +0.233 ±0.105 | +3.31 | screen ✓ |
| keltner_breakout@v13 | +er03 | 5Y | 1009 | +211.6 | +0.210 ±0.091 | +3.42 | screen ✓ |
| keltner_breakout@v13 | +er03 | 10Y | 1695 | +328.5 | +0.194 ±0.070 | +4.02 | screen ✓ |
| keltner_breakout@v13 | -er03 | 3Y | 31 | +4.4 | +0.143 ±0.485 | +0.49 | n<100 |
| keltner_breakout@v13 | -er03 | 5Y | 40 | -1.6 | -0.039 | -0.17 | n<100 |
| keltner_breakout@v13 | -er03 | 10Y | 77 | -8.3 | -0.107 | -0.58 | n<100 |
| keltner_breakout@v13 | +er05 | 3Y | 709 | +148.4 | +0.209 ±0.110 | +2.80 | screen ✓ |
| keltner_breakout@v13 | +er05 | 5Y | 858 | +159.3 | +0.186 ±0.096 | +2.83 | screen ✓ |
| keltner_breakout@v13 | +er05 | 10Y | 1461 | +271.9 | +0.186 ±0.074 | +3.62 | screen ✓ |
| keltner_breakout@v13 | -er05 | 3Y | 261 | +50.1 | +0.192 | +1.65 |  |
| keltner_breakout@v13 | -er05 | 5Y | 322 | +48.0 | +0.149 ±0.169 | +1.48 | screen ✓ |
| keltner_breakout@v13 | -er05 | 10Y | 530 | +51.3 | +0.097 ±0.124 | +1.27 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v13 | base | BTCUSD | H1 | 3Y | 131 | +43.0 | +0.328 ±0.324 | 1.684 | 12.6 |  |
| keltner_breakout@v13 | base | BTCUSD | H1 | 5Y | 157 | +55.2 | +0.352 ±0.288 | 1.732 | 12.6 |  |
| keltner_breakout@v13 | base | BTCUSD | H1 | 10Y | 232 | +83.8 | +0.361 ±0.241 | 1.738 | 12.6 | ! |
| keltner_breakout@v13 | base | BTCUSD | H4 | 3Y | 43 | +32.1 | +0.747 ±0.582 | 2.498 | 3.3 | n<100 |
| keltner_breakout@v13 | base | BTCUSD | H4 | 5Y | 56 | +32.0 | +0.572 ±0.475 | 2.118 | 5.1 | n<100 |
| keltner_breakout@v13 | base | BTCUSD | H4 | 10Y | 92 | +46.7 | +0.508 ±0.345 | 2.031 | 8.1 | n<100 ! |
| keltner_breakout@v13 | base | XAUUSD | H1 | 3Y | 174 | +38.5 | +0.221 ±0.201 | 1.487 | 16.0 |  |
| keltner_breakout@v13 | base | XAUUSD | H1 | 5Y | 183 | +33.5 | +0.183 ±0.194 | 1.389 | 16.0 |  |
| keltner_breakout@v13 | base | XAUUSD | H1 | 10Y | 282 | +68.8 | +0.244 ±0.177 | 1.499 | 16.6 |  |
| keltner_breakout@v13 | base | XAUUSD | H4 | 3Y | 76 | +16.0 | +0.210 ±0.251 | 1.631 | 6.9 | n<100 |
| keltner_breakout@v13 | base | XAUUSD | H4 | 5Y | 79 | +12.9 | +0.164 ±0.245 | 1.456 | 6.9 | n<100 |
| keltner_breakout@v13 | base | XAUUSD | H4 | 10Y | 113 | +26.5 | +0.235 ±0.243 | 1.581 | 9.1 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 3Y | 154 | +17.6 | +0.114 ±0.251 | 1.206 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 5Y | 204 | +35.3 | +0.173 ±0.212 | 1.326 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H1 | 10Y | 380 | +51.5 | +0.135 ±0.141 | 1.266 | 21.2 |  |
| keltner_breakout@v13 | base | NAS100 | H4 | 3Y | 55 | +6.0 | +0.110 ±0.281 | 1.245 | 9.0 | n<100 |
| keltner_breakout@v13 | base | NAS100 | H4 | 5Y | 71 | +9.2 | +0.130 ±0.238 | 1.318 | 9.0 | n<100 |
| keltner_breakout@v13 | base | NAS100 | H4 | 10Y | 129 | +10.5 | +0.082 ±0.171 | 1.192 | 9.0 |  |
| keltner_breakout@v13 | base | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H1 | 10Y | 110 | -26.1 | -0.237 ±0.177 | 0.587 | 26.3 | ! |
| keltner_breakout@v13 | base | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v13 | base | XTIUSD | H4 | 10Y | 36 | -14.9 | -0.415 ±0.232 | 0.339 | 16.3 | n<100 ! |
| keltner_breakout@v13 | base | GER40 | H1 | 3Y | 143 | +30.2 | +0.211 ±0.268 | 1.403 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H1 | 5Y | 184 | +32.8 | +0.178 ±0.221 | 1.346 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H1 | 10Y | 256 | +58.5 | +0.228 ±0.190 | 1.442 | 13.5 |  |
| keltner_breakout@v13 | base | GER40 | H4 | 3Y | 56 | +6.3 | +0.113 ±0.316 | 1.222 | 7.8 | n<100 |
| keltner_breakout@v13 | base | GER40 | H4 | 5Y | 69 | +3.2 | +0.047 ±0.268 | 1.092 | 7.8 | n<100 |
| keltner_breakout@v13 | base | GER40 | H4 | 10Y | 91 | +13.7 | +0.151 ±0.232 | 1.329 | 7.8 | n<100 |
| keltner_breakout@v13 | +er03 | BTCUSD | H1 | 3Y | 130 | +41.0 | +0.316 ±0.325 | 1.652 | 12.6 |  |
| keltner_breakout@v13 | +er03 | BTCUSD | H1 | 5Y | 155 | +53.7 | +0.347 ±0.290 | 1.717 | 12.6 |  |
| keltner_breakout@v13 | +er03 | BTCUSD | H1 | 10Y | 229 | +82.9 | +0.362 ±0.244 | 1.736 | 12.6 | ! |
| keltner_breakout@v13 | +er03 | BTCUSD | H4 | 3Y | 43 | +32.1 | +0.747 ±0.582 | 2.498 | 3.3 | n<100 |
| keltner_breakout@v13 | +er03 | BTCUSD | H4 | 5Y | 56 | +32.0 | +0.572 ±0.475 | 2.118 | 5.1 | n<100 |
| keltner_breakout@v13 | +er03 | BTCUSD | H4 | 10Y | 91 | +47.4 | +0.520 ±0.348 | 2.061 | 8.4 | n<100 ! |
| keltner_breakout@v13 | +er03 | XAUUSD | H1 | 3Y | 172 | +39.6 | +0.230 ±0.202 | 1.515 | 14.0 |  |
| keltner_breakout@v13 | +er03 | XAUUSD | H1 | 5Y | 181 | +34.6 | +0.191 ±0.195 | 1.412 | 14.0 |  |
| keltner_breakout@v13 | +er03 | XAUUSD | H1 | 10Y | 280 | +69.9 | +0.250 ±0.178 | 1.515 | 15.2 |  |
| keltner_breakout@v13 | +er03 | XAUUSD | H4 | 3Y | 74 | +15.5 | +0.209 ±0.257 | 1.616 | 7.6 | n<100 |
| keltner_breakout@v13 | +er03 | XAUUSD | H4 | 5Y | 76 | +13.4 | +0.177 ±0.253 | 1.496 | 7.6 | n<100 |
| keltner_breakout@v13 | +er03 | XAUUSD | H4 | 10Y | 108 | +29.0 | +0.269 ±0.252 | 1.685 | 8.0 |  |
| keltner_breakout@v13 | +er03 | NAS100 | H1 | 3Y | 151 | +20.0 | +0.132 ±0.255 | 1.241 | 21.2 |  |
| keltner_breakout@v13 | +er03 | NAS100 | H1 | 5Y | 201 | +37.7 | +0.188 ±0.214 | 1.356 | 21.2 |  |
| keltner_breakout@v13 | +er03 | NAS100 | H1 | 10Y | 374 | +54.3 | +0.145 ±0.143 | 1.288 | 21.2 |  |
| keltner_breakout@v13 | +er03 | NAS100 | H4 | 3Y | 55 | +6.0 | +0.110 ±0.281 | 1.245 | 9.0 | n<100 |
| keltner_breakout@v13 | +er03 | NAS100 | H4 | 5Y | 71 | +9.2 | +0.130 ±0.238 | 1.318 | 9.0 | n<100 |
| keltner_breakout@v13 | +er03 | NAS100 | H4 | 10Y | 128 | +9.4 | +0.073 ±0.167 | 1.174 | 9.0 |  |
| keltner_breakout@v13 | +er03 | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v13 | +er03 | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v13 | +er03 | XTIUSD | H1 | 10Y | 109 | -25.1 | -0.230 ±0.178 | 0.597 | 25.3 | ! |
| keltner_breakout@v13 | +er03 | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v13 | +er03 | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v13 | +er03 | XTIUSD | H4 | 10Y | 35 | -15.0 | -0.429 ±0.238 | 0.335 | 16.4 | n<100 ! |
| keltner_breakout@v13 | +er03 | GER40 | H1 | 3Y | 139 | +31.8 | +0.228 ±0.274 | 1.443 | 13.7 |  |
| keltner_breakout@v13 | +er03 | GER40 | H1 | 5Y | 179 | +35.4 | +0.198 ±0.226 | 1.391 | 13.7 |  |
| keltner_breakout@v13 | +er03 | GER40 | H1 | 10Y | 251 | +61.1 | +0.243 ±0.192 | 1.477 | 13.7 |  |
| keltner_breakout@v13 | +er03 | GER40 | H4 | 3Y | 55 | +7.3 | +0.134 ±0.320 | 1.268 | 7.7 | n<100 |
| keltner_breakout@v13 | +er03 | GER40 | H4 | 5Y | 68 | +4.3 | +0.063 ±0.270 | 1.125 | 7.7 | n<100 |
| keltner_breakout@v13 | +er03 | GER40 | H4 | 10Y | 90 | +14.7 | +0.164 ±0.234 | 1.363 | 7.7 | n<100 |
| keltner_breakout@v13 | -er03 | BTCUSD | H1 | 3Y | 5 | +0.1 | +0.026 ±1.312 | 1.043 | 2.0 | n<100 |
| keltner_breakout@v13 | -er03 | BTCUSD | H1 | 5Y | 7 | -1.4 | -0.194 ±0.940 | 0.7 | 3.5 | n<100 |
| keltner_breakout@v13 | -er03 | BTCUSD | H1 | 10Y | 11 | -0.1 | -0.005 ±0.886 | 0.992 | 6.2 | n<100 ! |
| keltner_breakout@v13 | -er03 | BTCUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | BTCUSD | H4 | 5Y | 1 | -0.5 | -0.493 | 0.0 | 0.5 | n<100 |
| keltner_breakout@v13 | -er03 | BTCUSD | H4 | 10Y | 3 | -2.3 | -0.765 ±0.247 | 0.0 | 2.3 | n<100 ! |
| keltner_breakout@v13 | -er03 | XAUUSD | H1 | 3Y | 7 | +7.1 | +1.021 ±1.581 | 3.333 | 2.3 | n<100 |
| keltner_breakout@v13 | -er03 | XAUUSD | H1 | 5Y | 8 | +6.1 | +0.766 ±1.431 | 2.504 | 3.3 | n<100 |
| keltner_breakout@v13 | -er03 | XAUUSD | H1 | 10Y | 11 | +2.9 | +0.262 ±1.108 | 1.393 | 6.6 | n<100 |
| keltner_breakout@v13 | -er03 | XAUUSD | H4 | 3Y | 5 | +3.3 | +0.661 ±0.622 | 15.279 | 0.2 | n<100 |
| keltner_breakout@v13 | -er03 | XAUUSD | H4 | 5Y | 6 | +2.3 | +0.381 ±0.686 | 2.825 | 1.0 | n<100 |
| keltner_breakout@v13 | -er03 | XAUUSD | H4 | 10Y | 8 | +0.3 | +0.033 ±0.626 | 1.08 | 3.0 | n<100 |
| keltner_breakout@v13 | -er03 | NAS100 | H1 | 3Y | 4 | -3.4 | -0.850 ±0.263 | 0.0 | 3.4 | n<100 |
| keltner_breakout@v13 | -er03 | NAS100 | H1 | 5Y | 7 | -4.4 | -0.624 ±0.311 | 0.014 | 4.4 | n<100 |
| keltner_breakout@v13 | -er03 | NAS100 | H1 | 10Y | 21 | -5.4 | -0.259 ±0.476 | 0.611 | 10.4 | n<100 |
| keltner_breakout@v13 | -er03 | NAS100 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | NAS100 | H4 | 10Y | 3 | +1.7 | +0.553 ±2.569 | 1.823 | 2.0 | n<100 |
| keltner_breakout@v13 | -er03 | XTIUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | XTIUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | XTIUSD | H1 | 10Y | 3 | -0.8 | -0.282 ±1.239 | 0.591 | 2.1 | n<100 ! |
| keltner_breakout@v13 | -er03 | XTIUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er03 | XTIUSD | H4 | 10Y | 1 | +0.1 | +0.086 | - | 0.0 | n<100 ! |
| keltner_breakout@v13 | -er03 | GER40 | H1 | 3Y | 8 | -0.7 | -0.087 ±0.771 | 0.841 | 3.2 | n<100 |
| keltner_breakout@v13 | -er03 | GER40 | H1 | 5Y | 9 | -1.7 | -0.191 ±0.701 | 0.682 | 4.1 | n<100 |
| keltner_breakout@v13 | -er03 | GER40 | H1 | 10Y | 13 | -1.5 | -0.113 ±0.628 | 0.813 | 5.1 | n<100 |
| keltner_breakout@v13 | -er03 | GER40 | H4 | 3Y | 2 | -2.1 | -1.026 ±0.032 | 0.0 | 2.1 | n<100 |
| keltner_breakout@v13 | -er03 | GER40 | H4 | 5Y | 2 | -2.1 | -1.026 ±0.032 | 0.0 | 2.1 | n<100 |
| keltner_breakout@v13 | -er03 | GER40 | H4 | 10Y | 3 | -3.1 | -1.021 ±0.020 | 0.0 | 3.1 | n<100 |
| keltner_breakout@v13 | +er05 | BTCUSD | H1 | 3Y | 120 | +31.5 | +0.262 ±0.288 | 1.542 | 12.6 |  |
| keltner_breakout@v13 | +er05 | BTCUSD | H1 | 5Y | 140 | +31.7 | +0.227 ±0.263 | 1.451 | 12.6 |  |
| keltner_breakout@v13 | +er05 | BTCUSD | H1 | 10Y | 208 | +60.5 | +0.291 ±0.238 | 1.572 | 12.6 | ! |
| keltner_breakout@v13 | +er05 | BTCUSD | H4 | 3Y | 37 | +28.5 | +0.770 ±0.613 | 2.536 | 4.1 | n<100 |
| keltner_breakout@v13 | +er05 | BTCUSD | H4 | 5Y | 47 | +29.9 | +0.636 ±0.514 | 2.259 | 4.1 | n<100 |
| keltner_breakout@v13 | +er05 | BTCUSD | H4 | 10Y | 79 | +45.6 | +0.578 ±0.367 | 2.219 | 6.5 | n<100 ! |
| keltner_breakout@v13 | +er05 | XAUUSD | H1 | 3Y | 144 | +21.1 | +0.146 ±0.224 | 1.31 | 21.3 |  |
| keltner_breakout@v13 | +er05 | XAUUSD | H1 | 5Y | 149 | +20.3 | +0.136 ±0.219 | 1.287 | 21.3 |  |
| keltner_breakout@v13 | +er05 | XAUUSD | H1 | 10Y | 236 | +49.3 | +0.209 ±0.195 | 1.426 | 24.0 |  |
| keltner_breakout@v13 | +er05 | XAUUSD | H4 | 3Y | 64 | +14.2 | +0.221 ±0.291 | 1.62 | 8.5 | n<100 |
| keltner_breakout@v13 | +er05 | XAUUSD | H4 | 5Y | 66 | +12.1 | +0.184 ±0.285 | 1.488 | 8.5 | n<100 |
| keltner_breakout@v13 | +er05 | XAUUSD | H4 | 10Y | 94 | +30.6 | +0.326 ±0.281 | 1.836 | 8.5 | n<100 |
| keltner_breakout@v13 | +er05 | NAS100 | H1 | 3Y | 125 | +10.8 | +0.086 ±0.276 | 1.151 | 17.1 |  |
| keltner_breakout@v13 | +er05 | NAS100 | H1 | 5Y | 165 | +27.0 | +0.164 ±0.233 | 1.305 | 17.1 |  |
| keltner_breakout@v13 | +er05 | NAS100 | H1 | 10Y | 316 | +34.8 | +0.110 ±0.154 | 1.21 | 17.1 |  |
| keltner_breakout@v13 | +er05 | NAS100 | H4 | 3Y | 47 | +9.0 | +0.191 ±0.319 | 1.436 | 8.2 | n<100 |
| keltner_breakout@v13 | +er05 | NAS100 | H4 | 5Y | 61 | +12.9 | +0.211 ±0.268 | 1.537 | 8.2 | n<100 |
| keltner_breakout@v13 | +er05 | NAS100 | H4 | 10Y | 115 | +11.8 | +0.102 ±0.178 | 1.251 | 8.2 |  |
| keltner_breakout@v13 | +er05 | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v13 | +er05 | XTIUSD | H1 | 5Y | 15 | -4.2 | -0.282 ±0.351 | 0.419 | 5.3 | n<100 |
| keltner_breakout@v13 | +er05 | XTIUSD | H1 | 10Y | 93 | -16.8 | -0.180 ±0.206 | 0.687 | 17.0 | n<100 ! |
| keltner_breakout@v13 | +er05 | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v13 | +er05 | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v13 | +er05 | XTIUSD | H4 | 10Y | 29 | -11.0 | -0.378 ±0.274 | 0.39 | 12.3 | n<100 ! |
| keltner_breakout@v13 | +er05 | GER40 | H1 | 3Y | 119 | +27.2 | +0.228 ±0.301 | 1.448 | 16.0 |  |
| keltner_breakout@v13 | +er05 | GER40 | H1 | 5Y | 152 | +26.4 | +0.174 ±0.248 | 1.34 | 16.0 |  |
| keltner_breakout@v13 | +er05 | GER40 | H1 | 10Y | 213 | +54.5 | +0.256 ±0.213 | 1.5 | 16.0 |  |
| keltner_breakout@v13 | +er05 | GER40 | H4 | 3Y | 48 | +7.7 | +0.161 ±0.349 | 1.333 | 5.0 | n<100 |
| keltner_breakout@v13 | +er05 | GER40 | H4 | 5Y | 59 | +6.0 | +0.101 ±0.294 | 1.214 | 5.0 | n<100 |
| keltner_breakout@v13 | +er05 | GER40 | H4 | 10Y | 78 | +12.4 | +0.159 ±0.249 | 1.361 | 5.0 | n<100 |
| keltner_breakout@v13 | -er05 | BTCUSD | H1 | 3Y | 33 | +17.6 | +0.535 ±0.949 | 1.881 | 7.2 | n<100 |
| keltner_breakout@v13 | -er05 | BTCUSD | H1 | 5Y | 45 | +27.0 | +0.601 ±0.726 | 2.101 | 8.2 | n<100 |
| keltner_breakout@v13 | -er05 | BTCUSD | H1 | 10Y | 70 | +28.6 | +0.409 ±0.501 | 1.773 | 8.2 | n<100 ! |
| keltner_breakout@v13 | -er05 | BTCUSD | H4 | 3Y | 13 | +2.7 | +0.205 ±0.952 | 1.392 | 3.7 | n<100 |
| keltner_breakout@v13 | -er05 | BTCUSD | H4 | 5Y | 17 | +0.7 | +0.040 ±0.741 | 1.073 | 5.7 | n<100 |
| keltner_breakout@v13 | -er05 | BTCUSD | H4 | 10Y | 25 | -0.2 | -0.006 ±0.589 | 0.989 | 6.8 | n<100 ! |
| keltner_breakout@v13 | -er05 | XAUUSD | H1 | 3Y | 63 | +16.2 | +0.257 ±0.318 | 1.531 | 6.9 | n<100 |
| keltner_breakout@v13 | -er05 | XAUUSD | H1 | 5Y | 68 | +10.9 | +0.160 ±0.303 | 1.304 | 11.8 | n<100 |
| keltner_breakout@v13 | -er05 | XAUUSD | H1 | 10Y | 99 | +18.1 | +0.183 ±0.291 | 1.34 | 13.0 | n<100 |
| keltner_breakout@v13 | -er05 | XAUUSD | H4 | 3Y | 24 | +2.3 | +0.096 ±0.357 | 1.282 | 2.4 | n<100 |
| keltner_breakout@v13 | -er05 | XAUUSD | H4 | 5Y | 25 | +1.3 | +0.051 ±0.350 | 1.139 | 2.4 | n<100 |
| keltner_breakout@v13 | -er05 | XAUUSD | H4 | 10Y | 36 | +4.5 | +0.124 ±0.374 | 1.285 | 5.1 | n<100 |
| keltner_breakout@v13 | -er05 | NAS100 | H1 | 3Y | 56 | +16.6 | +0.296 ±0.449 | 1.537 | 11.1 | n<100 |
| keltner_breakout@v13 | -er05 | NAS100 | H1 | 5Y | 72 | +18.0 | +0.249 ±0.387 | 1.437 | 11.1 | n<100 |
| keltner_breakout@v13 | -er05 | NAS100 | H1 | 10Y | 129 | +22.9 | +0.178 ±0.257 | 1.335 | 11.1 |  |
| keltner_breakout@v13 | -er05 | NAS100 | H4 | 3Y | 11 | -4.6 | -0.420 ±0.324 | 0.21 | 5.2 | n<100 |
| keltner_breakout@v13 | -er05 | NAS100 | H4 | 5Y | 14 | -5.3 | -0.378 ±0.281 | 0.227 | 5.6 | n<100 |
| keltner_breakout@v13 | -er05 | NAS100 | H4 | 10Y | 26 | -1.3 | -0.048 ±0.366 | 0.889 | 7.5 | n<100 |
| keltner_breakout@v13 | -er05 | XTIUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v13 | -er05 | XTIUSD | H1 | 5Y | 3 | -1.9 | -0.631 ±0.578 | 0.036 | 2.0 | n<100 |
| keltner_breakout@v13 | -er05 | XTIUSD | H1 | 10Y | 31 | -15.5 | -0.500 ±0.213 | 0.197 | 15.5 | n<100 ! |
| keltner_breakout@v13 | -er05 | XTIUSD | H4 | 3Y | 1 | -0.7 | -0.656 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v13 | -er05 | XTIUSD | H4 | 5Y | 2 | -1.7 | -0.833 ±0.292 | 0.0 | 1.7 | n<100 |
| keltner_breakout@v13 | -er05 | XTIUSD | H4 | 10Y | 13 | -6.8 | -0.526 ±0.295 | 0.181 | 7.3 | n<100 ! |
| keltner_breakout@v13 | -er05 | GER40 | H1 | 3Y | 48 | +0.6 | +0.013 ±0.368 | 1.022 | 13.7 | n<100 |
| keltner_breakout@v13 | -er05 | GER40 | H1 | 5Y | 61 | +0.9 | +0.015 ±0.317 | 1.027 | 18.6 | n<100 |
| keltner_breakout@v13 | -er05 | GER40 | H1 | 10Y | 81 | +0.9 | +0.011 ±0.271 | 1.02 | 18.6 | n<100 |
| keltner_breakout@v13 | -er05 | GER40 | H4 | 3Y | 12 | -0.6 | -0.050 ±0.621 | 0.918 | 4.8 | n<100 |
| keltner_breakout@v13 | -er05 | GER40 | H4 | 5Y | 15 | -2.0 | -0.130 ±0.521 | 0.791 | 4.8 | n<100 |
| keltner_breakout@v13 | -er05 | GER40 | H4 | 10Y | 20 | -0.0 | -0.001 ±0.496 | 0.999 | 5.9 | n<100 |

Data warnings:
- keltner_breakout@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|+er03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|+er03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|+er03|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|+er03|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|-er03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|-er03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|-er03|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|-er03|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|+er05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|+er05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|+er05|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|+er05|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|-er05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|-er05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|-er05|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|-er05|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
