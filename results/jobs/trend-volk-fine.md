# JOB trend-volk-fine | filter | keltner_breakout@v9, supertrend_ema200_trend@v12 | 2026-10-18 01:33 UTC | 196 runs in 2098s
Q: Where is the best threshold of the vol-scaled 12-month gate on keltner_breakout v9 and supertrend v12?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v9 | base | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v9 | +volk025 | 5Y | 1068 | +189.2 | +0.177 ±0.088 | +2.92 | screen ✓ |
| keltner_breakout@v9 | +volk025 | 10Y | 1920 | +277.9 | +0.145 ±0.064 | +3.21 | screen ✓ |
| keltner_breakout@v9 | -volk025 | 5Y | 165 | -0.9 | -0.006 ±0.198 | -0.04 |  |
| keltner_breakout@v9 | -volk025 | 10Y | 301 | -6.1 | -0.020 ±0.136 | -0.23 |  |
| keltner_breakout@v9 | +volk075 | 5Y | 852 | +192.2 | +0.226 ±0.099 | +3.31 | screen ✓ |
| keltner_breakout@v9 | +volk075 | 10Y | 1506 | +279.5 | +0.186 ±0.073 | +3.66 | screen ✓ |
| keltner_breakout@v9 | -volk075 | 5Y | 433 | -8.7 | -0.020 ±0.124 | -0.25 |  |
| keltner_breakout@v9 | -volk075 | 10Y | 729 | -12.5 | -0.017 ±0.095 | -0.27 |  |
| keltner_breakout@v9 | +volk15 | 5Y | 301 | +105.5 | +0.351 ±0.170 | +3.22 | screen ✓ |
| keltner_breakout@v9 | +volk15 | 10Y | 570 | +120.6 | +0.212 ±0.118 | +2.66 | screen ✓ |
| keltner_breakout@v9 | -volk15 | 5Y | 976 | +74.4 | +0.076 ±0.088 | +1.23 | screen ✓ |
| keltner_breakout@v9 | -volk15 | 10Y | 1662 | +143.1 | +0.086 ±0.067 | +1.85 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +202.4 | +0.182 ±0.083 | +3.36 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk025 | 5Y | 565 | +119.9 | +0.212 ±0.107 | +3.14 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk025 | 10Y | 908 | +207.7 | +0.229 ±0.097 | +3.61 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk025 | 5Y | 107 | -5.9 | -0.055 ±0.156 | -0.57 |  |
| supertrend_ema200_trend@v12 | -volk025 | 10Y | 206 | -5.3 | -0.026 ±0.135 | -0.32 |  |
| supertrend_ema200_trend@v12 | +volk075 | 5Y | 336 | +100.0 | +0.298 ±0.145 | +3.25 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk075 | 10Y | 554 | +148.0 | +0.267 ±0.113 | +3.58 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk075 | 5Y | 336 | +14.0 | +0.042 ±0.117 | +0.55 |  |
| supertrend_ema200_trend@v12 | -volk075 | 10Y | 560 | +54.5 | +0.097 ±0.121 | +1.27 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk15 | 5Y | 168 | +42.4 | +0.252 ±0.155 | +2.55 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk15 | 10Y | 251 | +54.6 | +0.217 ±0.134 | +2.42 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk15 | 5Y | 504 | +71.7 | +0.142 ±0.113 | +1.97 | screen ✓ |
| supertrend_ema200_trend@v12 | -volk15 | 10Y | 863 | +147.9 | +0.171 ±0.100 | +2.67 | screen ✓ |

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
| keltner_breakout@v9 | +volk025 | BTCUSD | H1 | 5Y | 154 | +36.0 | +0.234 ±0.281 | 1.477 | 14.8 |  |
| keltner_breakout@v9 | +volk025 | BTCUSD | H1 | 10Y | 261 | +74.6 | +0.286 ±0.217 | 1.579 | 14.8 | ! |
| keltner_breakout@v9 | +volk025 | BTCUSD | H4 | 5Y | 49 | +34.6 | +0.705 ±0.561 | 2.348 | 3.6 | n<100 |
| keltner_breakout@v9 | +volk025 | BTCUSD | H4 | 10Y | 102 | +53.1 | +0.521 ±0.352 | 2.005 | 5.4 | ! |
| keltner_breakout@v9 | +volk025 | XAUUSD | H1 | 5Y | 209 | +22.4 | +0.107 ±0.175 | 1.219 | 24.4 |  |
| keltner_breakout@v9 | +volk025 | XAUUSD | H1 | 10Y | 325 | +47.5 | +0.146 ±0.158 | 1.285 | 29.6 |  |
| keltner_breakout@v9 | +volk025 | XAUUSD | H4 | 5Y | 82 | +11.4 | +0.139 ±0.238 | 1.374 | 8.2 | n<100 |
| keltner_breakout@v9 | +volk025 | XAUUSD | H4 | 10Y | 121 | +24.0 | +0.199 ±0.231 | 1.475 | 10.6 |  |
| keltner_breakout@v9 | +volk025 | NAS100 | H1 | 5Y | 222 | +40.0 | +0.180 ±0.201 | 1.341 | 23.3 |  |
| keltner_breakout@v9 | +volk025 | NAS100 | H1 | 10Y | 425 | +39.0 | +0.092 ±0.131 | 1.175 | 25.7 |  |
| keltner_breakout@v9 | +volk025 | NAS100 | H4 | 5Y | 78 | +7.7 | +0.099 ±0.224 | 1.234 | 10.1 | n<100 |
| keltner_breakout@v9 | +volk025 | NAS100 | H4 | 10Y | 142 | +5.9 | +0.042 ±0.163 | 1.093 | 10.1 |  |
| keltner_breakout@v9 | +volk025 | XTIUSD | H1 | 5Y | 35 | -7.7 | -0.219 ±0.322 | 0.619 | 12.4 | n<100 |
| keltner_breakout@v9 | +volk025 | XTIUSD | H1 | 10Y | 130 | -29.0 | -0.223 ±0.168 | 0.616 | 32.8 | ! |
| keltner_breakout@v9 | +volk025 | XTIUSD | H4 | 5Y | 10 | -3.0 | -0.295 ±0.843 | 0.604 | 6.7 | n<100 |
| keltner_breakout@v9 | +volk025 | XTIUSD | H4 | 10Y | 44 | -16.1 | -0.365 ±0.262 | 0.431 | 21.2 | n<100 ! |
| keltner_breakout@v9 | +volk025 | GER40 | H1 | 5Y | 158 | +38.9 | +0.246 ±0.255 | 1.48 | 13.5 |  |
| keltner_breakout@v9 | +volk025 | GER40 | H1 | 10Y | 275 | +60.7 | +0.221 ±0.182 | 1.427 | 13.5 |  |
| keltner_breakout@v9 | +volk025 | GER40 | H4 | 5Y | 71 | +8.8 | +0.124 ±0.273 | 1.253 | 7.8 | n<100 |
| keltner_breakout@v9 | +volk025 | GER40 | H4 | 10Y | 95 | +18.0 | +0.189 ±0.231 | 1.422 | 7.8 | n<100 |
| keltner_breakout@v9 | -volk025 | BTCUSD | H1 | 5Y | 19 | -4.3 | -0.227 ±0.453 | 0.584 | 4.6 | n<100 |
| keltner_breakout@v9 | -volk025 | BTCUSD | H1 | 10Y | 27 | -13.0 | -0.481 ±0.344 | 0.317 | 13.0 | n<100 ! |
| keltner_breakout@v9 | -volk025 | BTCUSD | H4 | 5Y | 2 | +2.9 | +1.453 ±4.050 | 3.882 | 1.0 | n<100 |
| keltner_breakout@v9 | -volk025 | BTCUSD | H4 | 10Y | 3 | +2.9 | +0.972 ±2.468 | 3.891 | 1.0 | n<100 ! |
| keltner_breakout@v9 | -volk025 | XAUUSD | H1 | 5Y | 36 | -15.9 | -0.442 ±0.311 | 0.385 | 17.1 | n<100 |
| keltner_breakout@v9 | -volk025 | XAUUSD | H1 | 10Y | 58 | -13.2 | -0.228 ±0.266 | 0.639 | 18.0 | n<100 |
| keltner_breakout@v9 | -volk025 | XAUUSD | H4 | 5Y | 11 | -2.7 | -0.247 ±0.611 | 0.63 | 4.2 | n<100 |
| keltner_breakout@v9 | -volk025 | XAUUSD | H4 | 10Y | 17 | -0.1 | -0.004 ±0.488 | 0.993 | 4.2 | n<100 |
| keltner_breakout@v9 | -volk025 | NAS100 | H1 | 5Y | 21 | +5.3 | +0.254 ±0.527 | 1.536 | 6.6 | n<100 |
| keltner_breakout@v9 | -volk025 | NAS100 | H1 | 10Y | 47 | +2.5 | +0.054 ±0.328 | 1.105 | 8.3 | n<100 |
| keltner_breakout@v9 | -volk025 | NAS100 | H4 | 5Y | 7 | +3.1 | +0.446 ±0.568 | 4.02 | 1.0 | n<100 |
| keltner_breakout@v9 | -volk025 | NAS100 | H4 | 10Y | 14 | +3.3 | +0.235 ±0.444 | 1.785 | 2.1 | n<100 |
| keltner_breakout@v9 | -volk025 | XTIUSD | H1 | 5Y | 52 | -5.3 | -0.101 ±0.318 | 0.821 | 11.6 | n<100 |
| keltner_breakout@v9 | -volk025 | XTIUSD | H1 | 10Y | 59 | +0.1 | +0.001 ±0.314 | 1.003 | 11.6 | n<100 ! |
| keltner_breakout@v9 | -volk025 | XTIUSD | H4 | 5Y | 12 | +14.5 | +1.210 ±1.441 | 5.191 | 3.1 | n<100 |
| keltner_breakout@v9 | -volk025 | XTIUSD | H4 | 10Y | 16 | +18.1 | +1.134 ±1.079 | 6.238 | 3.1 | n<100 ! |
| keltner_breakout@v9 | -volk025 | GER40 | H1 | 5Y | 5 | +1.4 | +0.275 ±1.274 | 1.681 | 1.0 | n<100 |
| keltner_breakout@v9 | -volk025 | GER40 | H1 | 10Y | 48 | -5.4 | -0.112 ±0.306 | 0.804 | 7.7 | n<100 |
| keltner_breakout@v9 | -volk025 | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | -volk025 | GER40 | H4 | 10Y | 12 | -1.4 | -0.118 ±0.699 | 0.811 | 3.1 | n<100 |
| keltner_breakout@v9 | +volk075 | BTCUSD | H1 | 5Y | 111 | +30.1 | +0.271 ±0.354 | 1.548 | 12.7 |  |
| keltner_breakout@v9 | +volk075 | BTCUSD | H1 | 10Y | 199 | +63.9 | +0.321 ±0.261 | 1.638 | 12.7 | ! |
| keltner_breakout@v9 | +volk075 | BTCUSD | H4 | 5Y | 37 | +21.2 | +0.574 ±0.581 | 2.144 | 3.5 | n<100 |
| keltner_breakout@v9 | +volk075 | BTCUSD | H4 | 10Y | 81 | +26.8 | +0.331 ±0.342 | 1.64 | 8.2 | n<100 ! |
| keltner_breakout@v9 | +volk075 | XAUUSD | H1 | 5Y | 142 | +42.2 | +0.297 ±0.231 | 1.691 | 10.2 |  |
| keltner_breakout@v9 | +volk075 | XAUUSD | H1 | 10Y | 220 | +59.6 | +0.271 ±0.193 | 1.578 | 13.7 |  |
| keltner_breakout@v9 | +volk075 | XAUUSD | H4 | 5Y | 68 | +16.8 | +0.247 ±0.254 | 1.786 | 6.6 | n<100 |
| keltner_breakout@v9 | +volk075 | XAUUSD | H4 | 10Y | 97 | +24.4 | +0.252 ±0.253 | 1.657 | 6.6 | n<100 |
| keltner_breakout@v9 | +volk075 | NAS100 | H1 | 5Y | 189 | +44.8 | +0.237 ±0.226 | 1.457 | 13.0 |  |
| keltner_breakout@v9 | +volk075 | NAS100 | H1 | 10Y | 346 | +56.3 | +0.163 ±0.153 | 1.315 | 13.0 |  |
| keltner_breakout@v9 | +volk075 | NAS100 | H4 | 5Y | 70 | +8.7 | +0.124 ±0.241 | 1.299 | 9.0 | n<100 |
| keltner_breakout@v9 | +volk075 | NAS100 | H4 | 10Y | 122 | +11.5 | +0.094 ±0.178 | 1.223 | 9.0 |  |
| keltner_breakout@v9 | +volk075 | XTIUSD | H1 | 5Y | 11 | -1.0 | -0.088 ±0.413 | 0.733 | 2.1 | n<100 |
| keltner_breakout@v9 | +volk075 | XTIUSD | H1 | 10Y | 97 | -14.7 | -0.152 ±0.195 | 0.714 | 17.9 | n<100 ! |
| keltner_breakout@v9 | +volk075 | XTIUSD | H4 | 5Y | 3 | -2.4 | -0.800 ±0.347 | 0.0 | 2.4 | n<100 |
| keltner_breakout@v9 | +volk075 | XTIUSD | H4 | 10Y | 33 | -12.6 | -0.381 ±0.250 | 0.379 | 13.9 | n<100 ! |
| keltner_breakout@v9 | +volk075 | GER40 | H1 | 5Y | 159 | +27.3 | +0.172 ±0.235 | 1.336 | 11.8 |  |
| keltner_breakout@v9 | +volk075 | GER40 | H1 | 10Y | 228 | +51.3 | +0.225 ±0.200 | 1.436 | 11.8 |  |
| keltner_breakout@v9 | +volk075 | GER40 | H4 | 5Y | 62 | +4.5 | +0.072 ±0.278 | 1.146 | 6.8 | n<100 |
| keltner_breakout@v9 | +volk075 | GER40 | H4 | 10Y | 83 | +12.9 | +0.155 ±0.238 | 1.347 | 7.9 | n<100 |
| keltner_breakout@v9 | -volk075 | BTCUSD | H1 | 5Y | 64 | +1.4 | +0.022 ±0.317 | 1.045 | 6.7 | n<100 |
| keltner_breakout@v9 | -volk075 | BTCUSD | H1 | 10Y | 91 | -2.6 | -0.028 ±0.278 | 0.947 | 14.2 | n<100 ! |
| keltner_breakout@v9 | -volk075 | BTCUSD | H4 | 5Y | 15 | +12.3 | +0.819 ±1.196 | 2.441 | 2.5 | n<100 |
| keltner_breakout@v9 | -volk075 | BTCUSD | H4 | 10Y | 26 | +24.5 | +0.942 ±0.884 | 2.844 | 2.5 | n<100 ! |
| keltner_breakout@v9 | -volk075 | XAUUSD | H1 | 5Y | 106 | -39.1 | -0.369 ±0.178 | 0.444 | 43.3 |  |
| keltner_breakout@v9 | -volk075 | XAUUSD | H1 | 10Y | 166 | -28.7 | -0.173 ±0.197 | 0.723 | 44.5 |  |
| keltner_breakout@v9 | -volk075 | XAUUSD | H4 | 5Y | 30 | -4.2 | -0.141 ±0.465 | 0.776 | 9.9 | n<100 |
| keltner_breakout@v9 | -volk075 | XAUUSD | H4 | 10Y | 46 | +4.3 | +0.093 ±0.382 | 1.177 | 9.9 | n<100 |
| keltner_breakout@v9 | -volk075 | NAS100 | H1 | 5Y | 53 | +0.7 | +0.013 ±0.322 | 1.024 | 13.0 | n<100 |
| keltner_breakout@v9 | -volk075 | NAS100 | H1 | 10Y | 128 | -16.0 | -0.125 ±0.174 | 0.77 | 21.4 |  |
| keltner_breakout@v9 | -volk075 | NAS100 | H4 | 5Y | 14 | +0.5 | +0.039 ±0.409 | 1.107 | 1.7 | n<100 |
| keltner_breakout@v9 | -volk075 | NAS100 | H4 | 10Y | 33 | -3.4 | -0.102 ±0.284 | 0.787 | 5.1 | n<100 |
| keltner_breakout@v9 | -volk075 | XTIUSD | H1 | 5Y | 75 | -10.9 | -0.146 ±0.258 | 0.757 | 17.7 | n<100 |
| keltner_breakout@v9 | -volk075 | XTIUSD | H1 | 10Y | 90 | -12.9 | -0.144 ±0.239 | 0.763 | 21.9 | n<100 ! |
| keltner_breakout@v9 | -volk075 | XTIUSD | H4 | 5Y | 17 | +10.9 | +0.639 ±1.075 | 2.452 | 5.0 | n<100 |
| keltner_breakout@v9 | -volk075 | XTIUSD | H4 | 10Y | 25 | +11.5 | +0.461 ±0.751 | 2.103 | 5.0 | n<100 ! |
| keltner_breakout@v9 | -volk075 | GER40 | H1 | 5Y | 47 | +13.5 | +0.288 ±0.451 | 1.621 | 7.6 | n<100 |
| keltner_breakout@v9 | -volk075 | GER40 | H1 | 10Y | 97 | +5.2 | +0.053 ±0.266 | 1.1 | 8.4 | n<100 |
| keltner_breakout@v9 | -volk075 | GER40 | H4 | 5Y | 12 | +6.2 | +0.518 ±0.827 | 2.19 | 3.0 | n<100 |
| keltner_breakout@v9 | -volk075 | GER40 | H4 | 10Y | 27 | +5.6 | +0.207 ±0.500 | 1.4 | 4.9 | n<100 |
| keltner_breakout@v9 | +volk15 | BTCUSD | H1 | 5Y | 39 | +27.0 | +0.691 ±0.759 | 2.692 | 3.9 | n<100 |
| keltner_breakout@v9 | +volk15 | BTCUSD | H1 | 10Y | 88 | +27.6 | +0.313 ±0.407 | 1.618 | 14.1 | n<100 ! |
| keltner_breakout@v9 | +volk15 | BTCUSD | H4 | 5Y | 17 | +9.3 | +0.544 ±1.014 | 1.944 | 4.2 | n<100 |
| keltner_breakout@v9 | +volk15 | BTCUSD | H4 | 10Y | 41 | +17.0 | +0.414 ±0.539 | 1.815 | 4.2 | n<100 ! |
| keltner_breakout@v9 | +volk15 | XAUUSD | H1 | 5Y | 75 | +36.7 | +0.489 ±0.277 | 2.465 | 5.1 | n<100 |
| keltner_breakout@v9 | +volk15 | XAUUSD | H1 | 10Y | 84 | +35.3 | +0.421 ±0.266 | 2.123 | 6.4 | n<100 |
| keltner_breakout@v9 | +volk15 | XAUUSD | H4 | 5Y | 43 | +11.9 | +0.276 ±0.262 | 2.365 | 2.4 | n<100 |
| keltner_breakout@v9 | +volk15 | XAUUSD | H4 | 10Y | 46 | +11.3 | +0.246 ±0.249 | 2.164 | 2.8 | n<100 |
| keltner_breakout@v9 | +volk15 | NAS100 | H1 | 5Y | 67 | +4.7 | +0.071 ±0.368 | 1.118 | 10.3 | n<100 |
| keltner_breakout@v9 | +volk15 | NAS100 | H1 | 10Y | 137 | +17.9 | +0.131 ±0.256 | 1.232 | 10.3 |  |
| keltner_breakout@v9 | +volk15 | NAS100 | H4 | 5Y | 27 | +6.9 | +0.257 ±0.377 | 1.83 | 3.1 | n<100 |
| keltner_breakout@v9 | +volk15 | NAS100 | H4 | 10Y | 59 | +8.1 | +0.138 ±0.257 | 1.355 | 4.4 | n<100 |
| keltner_breakout@v9 | +volk15 | XTIUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +volk15 | XTIUSD | H1 | 10Y | 38 | -15.9 | -0.419 ±0.241 | 0.345 | 17.7 | n<100 ! |
| keltner_breakout@v9 | +volk15 | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +volk15 | XTIUSD | H4 | 10Y | 12 | -8.5 | -0.705 ±0.275 | 0.094 | 9.3 | n<100 ! |
| keltner_breakout@v9 | +volk15 | GER40 | H1 | 5Y | 22 | +9.5 | +0.432 ±0.599 | 1.959 | 2.9 | n<100 |
| keltner_breakout@v9 | +volk15 | GER40 | H1 | 10Y | 44 | +21.6 | +0.492 ±0.481 | 2.021 | 4.1 | n<100 |
| keltner_breakout@v9 | +volk15 | GER40 | H4 | 5Y | 11 | -0.5 | -0.041 ±0.522 | 0.916 | 3.1 | n<100 |
| keltner_breakout@v9 | +volk15 | GER40 | H4 | 10Y | 21 | +6.2 | +0.293 ±0.475 | 1.724 | 3.1 | n<100 |
| keltner_breakout@v9 | -volk15 | BTCUSD | H1 | 5Y | 133 | +3.6 | +0.027 ±0.244 | 1.052 | 19.7 |  |
| keltner_breakout@v9 | -volk15 | BTCUSD | H1 | 10Y | 200 | +33.9 | +0.170 ±0.227 | 1.329 | 19.7 | ! |
| keltner_breakout@v9 | -volk15 | BTCUSD | H4 | 5Y | 34 | +23.8 | +0.701 ±0.648 | 2.376 | 3.3 | n<100 |
| keltner_breakout@v9 | -volk15 | BTCUSD | H4 | 10Y | 64 | +34.7 | +0.542 ±0.447 | 2.035 | 4.4 | n<100 ! |
| keltner_breakout@v9 | -volk15 | XAUUSD | H1 | 5Y | 174 | -28.6 | -0.164 ±0.183 | 0.724 | 40.3 |  |
| keltner_breakout@v9 | -volk15 | XAUUSD | H1 | 10Y | 304 | +2.3 | +0.008 ±0.161 | 1.013 | 42.3 |  |
| keltner_breakout@v9 | -volk15 | XAUUSD | H4 | 5Y | 51 | -2.2 | -0.043 ±0.340 | 0.925 | 12.0 | n<100 |
| keltner_breakout@v9 | -volk15 | XAUUSD | H4 | 10Y | 93 | +15.0 | +0.162 ±0.288 | 1.307 | 13.3 | n<100 |
| keltner_breakout@v9 | -volk15 | NAS100 | H1 | 5Y | 178 | +41.2 | +0.231 ±0.219 | 1.468 | 22.6 |  |
| keltner_breakout@v9 | -volk15 | NAS100 | H1 | 10Y | 338 | +23.1 | +0.068 ±0.136 | 1.135 | 25.7 |  |
| keltner_breakout@v9 | -volk15 | NAS100 | H4 | 5Y | 58 | +1.2 | +0.021 ±0.254 | 1.044 | 9.8 | n<100 |
| keltner_breakout@v9 | -volk15 | NAS100 | H4 | 10Y | 97 | -0.6 | -0.006 ±0.189 | 0.986 | 9.8 | n<100 |
| keltner_breakout@v9 | -volk15 | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v9 | -volk15 | XTIUSD | H1 | 10Y | 152 | -14.3 | -0.094 ±0.178 | 0.83 | 20.8 | ! |
| keltner_breakout@v9 | -volk15 | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v9 | -volk15 | XTIUSD | H4 | 10Y | 47 | +6.4 | +0.137 ±0.433 | 1.287 | 8.5 | n<100 ! |
| keltner_breakout@v9 | -volk15 | GER40 | H1 | 5Y | 180 | +29.3 | +0.163 ±0.226 | 1.317 | 13.5 |  |
| keltner_breakout@v9 | -volk15 | GER40 | H1 | 10Y | 279 | +31.9 | +0.114 ±0.171 | 1.215 | 17.8 |  |
| keltner_breakout@v9 | -volk15 | GER40 | H4 | 5Y | 62 | +9.5 | +0.153 ±0.299 | 1.321 | 4.7 | n<100 |
| keltner_breakout@v9 | -volk15 | GER40 | H4 | 10Y | 88 | +10.6 | +0.121 ±0.242 | 1.255 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v12 | +volk025 | BTCUSD | H1 | 5Y | 186 | +43.9 | +0.236 ±0.209 | 1.597 | 5.5 |  |
| supertrend_ema200_trend@v12 | +volk025 | BTCUSD | H1 | 10Y | 306 | +70.5 | +0.230 ±0.190 | 1.51 | 14.0 | ! |
| supertrend_ema200_trend@v12 | +volk025 | BTCUSD | H4 | 5Y | 86 | +20.7 | +0.240 ±0.325 | 1.624 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk025 | BTCUSD | H4 | 10Y | 145 | +40.8 | +0.281 ±0.286 | 1.677 | 8.5 | ! |
| supertrend_ema200_trend@v12 | +volk025 | XAUUSD | H1 | 5Y | 193 | +20.9 | +0.108 ±0.142 | 1.27 | 16.2 |  |
| supertrend_ema200_trend@v12 | +volk025 | XAUUSD | H1 | 10Y | 301 | +45.5 | +0.151 ±0.126 | 1.38 | 19.1 |  |
| supertrend_ema200_trend@v12 | +volk025 | XAUUSD | H4 | 5Y | 100 | +34.5 | +0.345 ±0.251 | 2.031 | 7.3 |  |
| supertrend_ema200_trend@v12 | +volk025 | XAUUSD | H4 | 10Y | 156 | +51.0 | +0.327 ±0.227 | 1.949 | 7.3 |  |
| supertrend_ema200_trend@v12 | -volk025 | BTCUSD | H1 | 5Y | 20 | -1.7 | -0.085 ±0.392 | 0.787 | 6.1 | n<100 |
| supertrend_ema200_trend@v12 | -volk025 | BTCUSD | H1 | 10Y | 45 | -6.2 | -0.138 ±0.238 | 0.667 | 10.7 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk025 | BTCUSD | H4 | 5Y | 3 | +1.0 | +0.331 ±1.201 | 2.316 | 0.8 | n<100 |
| supertrend_ema200_trend@v12 | -volk025 | BTCUSD | H4 | 10Y | 12 | +9.1 | +0.754 ±1.152 | 2.703 | 2.9 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk025 | XAUUSD | H1 | 5Y | 57 | -1.5 | -0.027 ±0.228 | 0.935 | 8.7 | n<100 |
| supertrend_ema200_trend@v12 | -volk025 | XAUUSD | H1 | 10Y | 105 | -2.5 | -0.024 ±0.190 | 0.947 | 8.7 |  |
| supertrend_ema200_trend@v12 | -volk025 | XAUUSD | H4 | 5Y | 27 | -3.6 | -0.135 ±0.237 | 0.659 | 5.6 | n<100 |
| supertrend_ema200_trend@v12 | -volk025 | XAUUSD | H4 | 10Y | 44 | -5.7 | -0.129 ±0.183 | 0.666 | 7.6 | n<100 |
| supertrend_ema200_trend@v12 | +volk075 | BTCUSD | H1 | 5Y | 104 | +26.5 | +0.254 ±0.302 | 1.647 | 5.4 |  |
| supertrend_ema200_trend@v12 | +volk075 | BTCUSD | H1 | 10Y | 192 | +27.2 | +0.142 ±0.201 | 1.318 | 20.0 | ! |
| supertrend_ema200_trend@v12 | +volk075 | BTCUSD | H4 | 5Y | 48 | +10.2 | +0.212 ±0.435 | 1.54 | 6.8 | n<100 |
| supertrend_ema200_trend@v12 | +volk075 | BTCUSD | H4 | 10Y | 89 | +20.2 | +0.227 ±0.288 | 1.596 | 7.2 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk075 | XAUUSD | H1 | 5Y | 121 | +33.0 | +0.273 ±0.193 | 1.763 | 8.3 |  |
| supertrend_ema200_trend@v12 | +volk075 | XAUUSD | H1 | 10Y | 177 | +54.4 | +0.307 ±0.164 | 1.904 | 8.3 |  |
| supertrend_ema200_trend@v12 | +volk075 | XAUUSD | H4 | 5Y | 63 | +30.4 | +0.482 ±0.322 | 2.747 | 3.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk075 | XAUUSD | H4 | 10Y | 96 | +46.2 | +0.481 ±0.324 | 2.603 | 4.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk075 | BTCUSD | H1 | 5Y | 102 | +15.7 | +0.154 ±0.237 | 1.387 | 6.5 |  |
| supertrend_ema200_trend@v12 | -volk075 | BTCUSD | H1 | 10Y | 159 | +37.1 | +0.233 ±0.283 | 1.518 | 8.9 | ! |
| supertrend_ema200_trend@v12 | -volk075 | BTCUSD | H4 | 5Y | 41 | +11.5 | +0.280 ±0.464 | 1.763 | 6.0 | n<100 |
| supertrend_ema200_trend@v12 | -volk075 | BTCUSD | H4 | 10Y | 68 | +29.6 | +0.436 ±0.521 | 1.935 | 6.0 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk075 | XAUUSD | H1 | 5Y | 129 | -13.7 | -0.106 ±0.146 | 0.763 | 21.3 |  |
| supertrend_ema200_trend@v12 | -volk075 | XAUUSD | H1 | 10Y | 229 | -11.4 | -0.050 ±0.135 | 0.893 | 21.4 |  |
| supertrend_ema200_trend@v12 | -volk075 | XAUUSD | H4 | 5Y | 64 | +0.5 | +0.008 ±0.249 | 1.019 | 9.8 | n<100 |
| supertrend_ema200_trend@v12 | -volk075 | XAUUSD | H4 | 10Y | 104 | -0.9 | -0.008 ±0.179 | 0.979 | 10.3 |  |
| supertrend_ema200_trend@v12 | +volk15 | BTCUSD | H1 | 5Y | 43 | -2.4 | -0.055 ±0.254 | 0.869 | 5.2 | n<100 |
| supertrend_ema200_trend@v12 | +volk15 | BTCUSD | H1 | 10Y | 92 | +7.1 | +0.077 ±0.231 | 1.176 | 7.8 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk15 | BTCUSD | H4 | 5Y | 17 | -1.2 | -0.068 ±0.439 | 0.801 | 4.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk15 | BTCUSD | H4 | 10Y | 45 | +3.8 | +0.084 ±0.291 | 1.245 | 4.3 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk15 | XAUUSD | H1 | 5Y | 75 | +24.6 | +0.327 ±0.225 | 2.046 | 3.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk15 | XAUUSD | H1 | 10Y | 80 | +23.4 | +0.292 ±0.215 | 1.907 | 4.2 | n<100 |
| supertrend_ema200_trend@v12 | +volk15 | XAUUSD | H4 | 5Y | 33 | +21.3 | +0.646 ±0.428 | 4.256 | 1.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk15 | XAUUSD | H4 | 10Y | 34 | +20.2 | +0.596 ±0.424 | 3.656 | 1.4 | n<100 |
| supertrend_ema200_trend@v12 | -volk15 | BTCUSD | H1 | 5Y | 163 | +44.5 | +0.273 ±0.233 | 1.703 | 6.5 |  |
| supertrend_ema200_trend@v12 | -volk15 | BTCUSD | H1 | 10Y | 259 | +57.2 | +0.221 ±0.213 | 1.49 | 14.9 | ! |
| supertrend_ema200_trend@v12 | -volk15 | BTCUSD | H4 | 5Y | 72 | +22.8 | +0.317 ±0.376 | 1.812 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk15 | BTCUSD | H4 | 10Y | 112 | +46.1 | +0.411 ±0.371 | 1.92 | 8.5 | ! |
| supertrend_ema200_trend@v12 | -volk15 | XAUUSD | H1 | 5Y | 175 | -5.2 | -0.030 ±0.143 | 0.933 | 21.4 |  |
| supertrend_ema200_trend@v12 | -volk15 | XAUUSD | H1 | 10Y | 326 | +19.6 | +0.060 ±0.120 | 1.139 | 21.4 |  |
| supertrend_ema200_trend@v12 | -volk15 | XAUUSD | H4 | 5Y | 94 | +9.6 | +0.102 ±0.230 | 1.254 | 9.9 | n<100 |
| supertrend_ema200_trend@v12 | -volk15 | XAUUSD | H4 | 10Y | 166 | +25.1 | +0.151 ±0.202 | 1.397 | 9.9 |  |

Data warnings:
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk025|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk025|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk025|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk025|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk025|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk025|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk025|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk025|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk075|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk075|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk075|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk075|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk075|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk075|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk075|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk075|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk15|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk15|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+volk15|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+volk15|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk15|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk15|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-volk15|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-volk15|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk025|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk025|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk025|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk025|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk075|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk075|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk075|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk075|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk15|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+volk15|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk15|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-volk15|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
