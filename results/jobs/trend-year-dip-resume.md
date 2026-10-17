# JOB trend-year-dip-resume | filter | supertrend_ema200_trend@v12, keltner_breakout@v9 | 2026-10-17 09:18 UTC | 140 runs in 1274s
Q: Do the gated trend entries that resume the year's trend after a 1- or 3-month pullback earn more?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +202.4 | +0.182 ±0.083 | +3.36 | screen ✓ |
| supertrend_ema200_trend@v12 | +d1_mom1_against | 5Y | 167 | +54.2 | +0.325 ±0.197 | +2.59 | screen ✓ |
| supertrend_ema200_trend@v12 | +d1_mom1_against | 10Y | 296 | +66.0 | +0.223 ±0.172 | +2.11 | screen ✓ |
| supertrend_ema200_trend@v12 | -d1_mom1_against | 5Y | 505 | +59.8 | +0.118 ±0.106 | +1.77 | screen ✓ |
| supertrend_ema200_trend@v12 | -d1_mom1_against | 10Y | 818 | +136.5 | +0.167 ±0.095 | +2.68 | screen ✓ |
| supertrend_ema200_trend@v12 | +d1_mom3_against | 5Y | 141 | +58.3 | +0.414 ±0.268 | +2.49 | screen ✓ |
| supertrend_ema200_trend@v12 | +d1_mom3_against | 10Y | 260 | +51.8 | +0.199 ±0.187 | +1.75 | screen ✓ |
| supertrend_ema200_trend@v12 | -d1_mom3_against | 5Y | 531 | +55.8 | +0.105 ±0.094 | +1.72 | screen ✓ |
| supertrend_ema200_trend@v12 | -d1_mom3_against | 10Y | 854 | +150.7 | +0.176 ±0.092 | +2.87 | screen ✓ |
| keltner_breakout@v9 | base | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v9 | base | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v9 | +d1_mom1_against | 5Y | 375 | +8.5 | +0.023 ±0.139 | +0.24 |  |
| keltner_breakout@v9 | +d1_mom1_against | 10Y | 643 | +42.7 | +0.066 ±0.108 | +0.92 | screen ✓ |
| keltner_breakout@v9 | -d1_mom1_against | 5Y | 877 | +186.3 | +0.212 ±0.099 | +3.27 | screen ✓ |
| keltner_breakout@v9 | -d1_mom1_against | 10Y | 1620 | +252.5 | +0.156 ±0.069 | +3.31 | screen ✓ |
| keltner_breakout@v9 | +d1_mom3_against | 5Y | 290 | +38.0 | +0.131 ±0.161 | +1.09 | screen ✓ |
| keltner_breakout@v9 | +d1_mom3_against | 10Y | 511 | +66.9 | +0.131 ±0.126 | +1.42 | screen ✓ |
| keltner_breakout@v9 | -d1_mom3_against | 5Y | 945 | +146.0 | +0.155 ±0.093 | +2.49 | screen ✓ |
| keltner_breakout@v9 | -d1_mom3_against | 10Y | 1738 | +208.1 | +0.120 ±0.065 | +2.70 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v12 | +d1_mom1_against | BTCUSD | H1 | 5Y | 54 | +28.1 | +0.520 ±0.397 | 2.46 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom1_against | BTCUSD | H1 | 10Y | 84 | +14.1 | +0.168 ±0.312 | 1.353 | 17.6 | n<100 ! |
| supertrend_ema200_trend@v12 | +d1_mom1_against | BTCUSD | H4 | 5Y | 28 | +8.2 | +0.293 ±0.429 | 1.99 | 2.8 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom1_against | BTCUSD | H4 | 10Y | 46 | +25.1 | +0.546 ±0.668 | 2.317 | 5.3 | n<100 ! |
| supertrend_ema200_trend@v12 | +d1_mom1_against | XAUUSD | H1 | 5Y | 55 | -0.9 | -0.016 ±0.272 | 0.965 | 10.0 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom1_against | XAUUSD | H1 | 10Y | 113 | +4.1 | +0.036 ±0.223 | 1.079 | 14.3 |  |
| supertrend_ema200_trend@v12 | +d1_mom1_against | XAUUSD | H4 | 5Y | 30 | +18.8 | +0.628 ±0.518 | 3.791 | 2.5 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom1_against | XAUUSD | H4 | 10Y | 53 | +22.6 | +0.426 ±0.333 | 2.646 | 2.5 | n<100 |
| supertrend_ema200_trend@v12 | -d1_mom1_against | BTCUSD | H1 | 5Y | 152 | +14.1 | +0.093 ±0.218 | 1.226 | 11.9 |  |
| supertrend_ema200_trend@v12 | -d1_mom1_against | BTCUSD | H1 | 10Y | 267 | +50.2 | +0.188 ±0.199 | 1.429 | 15.4 | ! |
| supertrend_ema200_trend@v12 | -d1_mom1_against | BTCUSD | H4 | 5Y | 61 | +13.4 | +0.220 ±0.418 | 1.525 | 8.9 | n<100 |
| supertrend_ema200_trend@v12 | -d1_mom1_against | BTCUSD | H4 | 10Y | 111 | +24.7 | +0.223 ±0.280 | 1.532 | 10.2 | ! |
| supertrend_ema200_trend@v12 | -d1_mom1_against | XAUUSD | H1 | 5Y | 195 | +20.2 | +0.104 ±0.136 | 1.268 | 14.5 |  |
| supertrend_ema200_trend@v12 | -d1_mom1_against | XAUUSD | H1 | 10Y | 293 | +38.9 | +0.133 ±0.119 | 1.338 | 14.5 |  |
| supertrend_ema200_trend@v12 | -d1_mom1_against | XAUUSD | H4 | 5Y | 97 | +12.1 | +0.124 ±0.214 | 1.322 | 12.0 | n<100 |
| supertrend_ema200_trend@v12 | -d1_mom1_against | XAUUSD | H4 | 10Y | 147 | +22.7 | +0.155 ±0.218 | 1.399 | 12.0 |  |
| supertrend_ema200_trend@v12 | +d1_mom3_against | BTCUSD | H1 | 5Y | 63 | +36.9 | +0.586 ±0.433 | 2.993 | 3.1 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom3_against | BTCUSD | H1 | 10Y | 102 | +20.1 | +0.197 ±0.312 | 1.443 | 20.8 | ! |
| supertrend_ema200_trend@v12 | +d1_mom3_against | BTCUSD | H4 | 5Y | 9 | +11.7 | +1.295 ±1.710 | 7.533 | 1.7 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom3_against | BTCUSD | H4 | 10Y | 23 | +13.2 | +0.572 ±0.905 | 2.157 | 7.4 | n<100 ! |
| supertrend_ema200_trend@v12 | +d1_mom3_against | XAUUSD | H1 | 5Y | 49 | -0.3 | -0.006 ±0.315 | 0.988 | 13.2 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom3_against | XAUUSD | H1 | 10Y | 103 | +1.8 | +0.018 ±0.243 | 1.036 | 16.2 |  |
| supertrend_ema200_trend@v12 | +d1_mom3_against | XAUUSD | H4 | 5Y | 20 | +10.0 | +0.501 ±0.714 | 2.649 | 3.6 | n<100 |
| supertrend_ema200_trend@v12 | +d1_mom3_against | XAUUSD | H4 | 10Y | 32 | +16.7 | +0.523 ±0.541 | 2.743 | 3.6 | n<100 |
| supertrend_ema200_trend@v12 | -d1_mom3_against | BTCUSD | H1 | 5Y | 143 | +5.3 | +0.037 ±0.198 | 1.084 | 9.4 |  |
| supertrend_ema200_trend@v12 | -d1_mom3_against | BTCUSD | H1 | 10Y | 249 | +44.2 | +0.178 ±0.201 | 1.396 | 11.7 | ! |
| supertrend_ema200_trend@v12 | -d1_mom3_against | BTCUSD | H4 | 5Y | 80 | +10.0 | +0.125 ±0.292 | 1.311 | 11.0 | n<100 |
| supertrend_ema200_trend@v12 | -d1_mom3_against | BTCUSD | H4 | 10Y | 134 | +36.7 | +0.274 ±0.287 | 1.677 | 11.0 | ! |
| supertrend_ema200_trend@v12 | -d1_mom3_against | XAUUSD | H1 | 5Y | 201 | +19.6 | +0.098 ±0.130 | 1.257 | 17.5 |  |
| supertrend_ema200_trend@v12 | -d1_mom3_against | XAUUSD | H1 | 10Y | 303 | +41.2 | +0.136 ±0.115 | 1.355 | 19.2 |  |
| supertrend_ema200_trend@v12 | -d1_mom3_against | XAUUSD | H4 | 5Y | 107 | +20.9 | +0.195 ±0.205 | 1.548 | 8.1 |  |
| supertrend_ema200_trend@v12 | -d1_mom3_against | XAUUSD | H4 | 10Y | 168 | +28.6 | +0.170 ±0.192 | 1.468 | 8.2 |  |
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
| keltner_breakout@v9 | +d1_mom1_against | BTCUSD | H1 | 5Y | 76 | +0.4 | +0.006 ±0.254 | 1.013 | 10.6 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | BTCUSD | H1 | 10Y | 119 | +7.5 | +0.063 ±0.256 | 1.128 | 11.4 | ! |
| keltner_breakout@v9 | +d1_mom1_against | BTCUSD | H4 | 5Y | 16 | -7.8 | -0.484 ±0.419 | 0.359 | 7.8 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | BTCUSD | H4 | 10Y | 27 | -5.9 | -0.217 ±0.375 | 0.652 | 9.5 | n<100 ! |
| keltner_breakout@v9 | +d1_mom1_against | XAUUSD | H1 | 5Y | 72 | -15.1 | -0.210 ±0.307 | 0.648 | 16.3 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | XAUUSD | H1 | 10Y | 129 | +2.5 | +0.019 ±0.267 | 1.035 | 19.6 |  |
| keltner_breakout@v9 | +d1_mom1_against | XAUUSD | H4 | 5Y | 13 | +3.5 | +0.270 ±0.884 | 1.538 | 2.6 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | XAUUSD | H4 | 10Y | 24 | +7.8 | +0.326 ±0.609 | 1.73 | 3.9 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | NAS100 | H1 | 5Y | 70 | +26.2 | +0.374 ±0.392 | 1.763 | 11.5 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | NAS100 | H1 | 10Y | 120 | +11.9 | +0.099 ±0.255 | 1.19 | 18.3 |  |
| keltner_breakout@v9 | +d1_mom1_against | NAS100 | H4 | 5Y | 14 | -3.3 | -0.236 ±0.355 | 0.517 | 4.2 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | NAS100 | H4 | 10Y | 21 | -8.0 | -0.383 ±0.286 | 0.357 | 8.0 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | XTIUSD | H1 | 5Y | 38 | -15.0 | -0.396 ±0.336 | 0.454 | 19.4 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | XTIUSD | H1 | 10Y | 59 | -10.6 | -0.180 ±0.297 | 0.714 | 19.4 | n<100 ! |
| keltner_breakout@v9 | +d1_mom1_against | XTIUSD | H4 | 5Y | 2 | -0.9 | -0.463 ±0.919 | 0.094 | 1.0 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | XTIUSD | H4 | 10Y | 7 | +1.4 | +0.198 ±0.464 | 2.114 | 1.1 | n<100 ! |
| keltner_breakout@v9 | +d1_mom1_against | GER40 | H1 | 5Y | 60 | +18.9 | +0.315 ±0.422 | 1.624 | 7.0 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | GER40 | H1 | 10Y | 112 | +34.3 | +0.307 ±0.281 | 1.648 | 7.0 |  |
| keltner_breakout@v9 | +d1_mom1_against | GER40 | H4 | 5Y | 14 | +1.6 | +0.115 ±0.464 | 1.292 | 2.8 | n<100 |
| keltner_breakout@v9 | +d1_mom1_against | GER40 | H4 | 10Y | 25 | +1.8 | +0.071 ±0.339 | 1.17 | 2.8 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | BTCUSD | H1 | 5Y | 100 | +36.0 | +0.360 ±0.411 | 1.669 | 9.7 |  |
| keltner_breakout@v9 | -d1_mom1_against | BTCUSD | H1 | 10Y | 174 | +63.3 | +0.364 ±0.293 | 1.686 | 11.1 | ! |
| keltner_breakout@v9 | -d1_mom1_against | BTCUSD | H4 | 5Y | 36 | +41.4 | +1.151 ±0.708 | 3.691 | 3.6 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | BTCUSD | H4 | 10Y | 80 | +60.8 | +0.759 ±0.426 | 2.605 | 4.5 | n<100 ! |
| keltner_breakout@v9 | -d1_mom1_against | XAUUSD | H1 | 5Y | 177 | +17.6 | +0.099 ±0.179 | 1.197 | 26.1 |  |
| keltner_breakout@v9 | -d1_mom1_against | XAUUSD | H1 | 10Y | 261 | +30.6 | +0.117 ±0.160 | 1.225 | 26.1 |  |
| keltner_breakout@v9 | -d1_mom1_against | XAUUSD | H4 | 5Y | 85 | +4.9 | +0.058 ±0.216 | 1.142 | 10.3 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | XAUUSD | H4 | 10Y | 118 | +17.5 | +0.148 ±0.219 | 1.345 | 10.3 |  |
| keltner_breakout@v9 | -d1_mom1_against | NAS100 | H1 | 5Y | 178 | +24.8 | +0.139 ±0.216 | 1.259 | 13.8 |  |
| keltner_breakout@v9 | -d1_mom1_against | NAS100 | H1 | 10Y | 358 | +38.6 | +0.108 ±0.140 | 1.207 | 16.3 |  |
| keltner_breakout@v9 | -d1_mom1_against | NAS100 | H4 | 5Y | 71 | +11.5 | +0.162 ±0.240 | 1.407 | 7.8 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | NAS100 | H4 | 10Y | 135 | +15.9 | +0.118 ±0.168 | 1.286 | 7.8 |  |
| keltner_breakout@v9 | -d1_mom1_against | XTIUSD | H1 | 5Y | 50 | +7.8 | +0.155 ±0.331 | 1.368 | 6.8 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | XTIUSD | H1 | 10Y | 131 | -13.4 | -0.102 ±0.183 | 0.807 | 25.3 | ! |
| keltner_breakout@v9 | -d1_mom1_against | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v9 | -d1_mom1_against | GER40 | H1 | 5Y | 114 | +23.9 | +0.210 ±0.289 | 1.415 | 12.3 |  |
| keltner_breakout@v9 | -d1_mom1_against | GER40 | H1 | 10Y | 227 | +28.0 | +0.123 ±0.189 | 1.229 | 18.5 |  |
| keltner_breakout@v9 | -d1_mom1_against | GER40 | H4 | 5Y | 48 | +9.1 | +0.189 ±0.368 | 1.376 | 6.0 | n<100 |
| keltner_breakout@v9 | -d1_mom1_against | GER40 | H4 | 10Y | 85 | +13.7 | +0.162 ±0.259 | 1.336 | 10.3 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | BTCUSD | H1 | 5Y | 66 | +1.6 | +0.024 ±0.306 | 1.049 | 7.2 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | BTCUSD | H1 | 10Y | 107 | +16.5 | +0.154 ±0.314 | 1.294 | 7.2 | ! |
| keltner_breakout@v9 | +d1_mom3_against | BTCUSD | H4 | 5Y | 15 | +17.7 | +1.179 ±1.181 | 3.935 | 2.7 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | BTCUSD | H4 | 10Y | 29 | +24.6 | +0.847 ±0.712 | 2.991 | 3.1 | n<100 ! |
| keltner_breakout@v9 | +d1_mom3_against | XAUUSD | H1 | 5Y | 48 | -0.1 | -0.001 ±0.438 | 0.998 | 11.0 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | XAUUSD | H1 | 10Y | 87 | +8.3 | +0.096 ±0.372 | 1.158 | 11.8 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | XAUUSD | H4 | 5Y | 14 | +7.6 | +0.545 ±0.858 | 2.33 | 3.6 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | XAUUSD | H4 | 10Y | 25 | +9.3 | +0.370 ±0.610 | 1.839 | 5.2 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | NAS100 | H1 | 5Y | 53 | +10.0 | +0.190 ±0.357 | 1.39 | 7.6 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | NAS100 | H1 | 10Y | 93 | -1.1 | -0.012 ±0.239 | 0.977 | 15.2 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | NAS100 | H4 | 5Y | 13 | +2.3 | +0.177 ±0.547 | 1.449 | 2.1 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | NAS100 | H4 | 10Y | 21 | +0.5 | +0.026 ±0.388 | 1.059 | 2.7 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | XTIUSD | H1 | 5Y | 39 | -13.0 | -0.332 ±0.316 | 0.509 | 17.9 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | XTIUSD | H1 | 10Y | 60 | -5.5 | -0.092 ±0.278 | 0.835 | 17.9 | n<100 ! |
| keltner_breakout@v9 | +d1_mom3_against | XTIUSD | H4 | 5Y | 7 | -1.0 | -0.144 ±0.421 | 0.587 | 2.0 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | XTIUSD | H4 | 10Y | 16 | +0.4 | +0.024 ±0.343 | 1.077 | 2.0 | n<100 ! |
| keltner_breakout@v9 | +d1_mom3_against | GER40 | H1 | 5Y | 27 | +6.6 | +0.244 ±0.569 | 1.502 | 3.2 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | GER40 | H1 | 10Y | 60 | +7.6 | +0.126 ±0.338 | 1.243 | 9.0 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | GER40 | H4 | 5Y | 8 | +6.1 | +0.765 ±0.822 | 4.438 | 1.0 | n<100 |
| keltner_breakout@v9 | +d1_mom3_against | GER40 | H4 | 10Y | 13 | +6.4 | +0.494 ±0.587 | 2.63 | 1.7 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | BTCUSD | H1 | 5Y | 110 | +29.4 | +0.268 ±0.358 | 1.537 | 11.7 |  |
| keltner_breakout@v9 | -d1_mom3_against | BTCUSD | H1 | 10Y | 188 | +46.8 | +0.249 ±0.255 | 1.488 | 11.7 | ! |
| keltner_breakout@v9 | -d1_mom3_against | BTCUSD | H4 | 5Y | 38 | +16.0 | +0.422 ±0.565 | 1.731 | 4.7 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | BTCUSD | H4 | 10Y | 79 | +30.1 | +0.380 ±0.377 | 1.702 | 7.4 | n<100 ! |
| keltner_breakout@v9 | -d1_mom3_against | XAUUSD | H1 | 5Y | 201 | +6.9 | +0.035 ±0.163 | 1.068 | 39.7 |  |
| keltner_breakout@v9 | -d1_mom3_against | XAUUSD | H1 | 10Y | 301 | +27.9 | +0.093 ±0.145 | 1.183 | 39.7 |  |
| keltner_breakout@v9 | -d1_mom3_against | XAUUSD | H4 | 5Y | 82 | -0.4 | -0.005 ±0.207 | 0.988 | 11.6 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | XAUUSD | H4 | 10Y | 117 | +17.1 | +0.146 ±0.220 | 1.34 | 12.7 |  |
| keltner_breakout@v9 | -d1_mom3_against | NAS100 | H1 | 5Y | 190 | +34.8 | +0.183 ±0.221 | 1.342 | 18.0 |  |
| keltner_breakout@v9 | -d1_mom3_against | NAS100 | H1 | 10Y | 379 | +44.1 | +0.116 ±0.140 | 1.225 | 19.4 |  |
| keltner_breakout@v9 | -d1_mom3_against | NAS100 | H4 | 5Y | 71 | +6.9 | +0.098 ±0.231 | 1.239 | 9.7 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | NAS100 | H4 | 10Y | 134 | +8.4 | +0.063 ±0.166 | 1.145 | 9.7 |  |
| keltner_breakout@v9 | -d1_mom3_against | XTIUSD | H1 | 5Y | 48 | +0.0 | +0.000 ±0.324 | 1.001 | 6.6 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | XTIUSD | H1 | 10Y | 132 | -26.5 | -0.201 ±0.178 | 0.655 | 30.9 | ! |
| keltner_breakout@v9 | -d1_mom3_against | XTIUSD | H4 | 5Y | 13 | +9.5 | +0.729 ±1.415 | 2.274 | 4.5 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | XTIUSD | H4 | 10Y | 45 | -1.2 | -0.027 ±0.454 | 0.955 | 16.0 | n<100 ! |
| keltner_breakout@v9 | -d1_mom3_against | GER40 | H1 | 5Y | 139 | +37.9 | +0.273 ±0.281 | 1.536 | 15.6 |  |
| keltner_breakout@v9 | -d1_mom3_against | GER40 | H1 | 10Y | 266 | +51.9 | +0.195 ±0.185 | 1.371 | 15.6 |  |
| keltner_breakout@v9 | -d1_mom3_against | GER40 | H4 | 5Y | 53 | +4.9 | +0.092 ±0.329 | 1.177 | 8.9 | n<100 |
| keltner_breakout@v9 | -d1_mom3_against | GER40 | H4 | 10Y | 97 | +9.6 | +0.099 ±0.229 | 1.203 | 8.9 | n<100 |

Data warnings:
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+d1_mom1_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+d1_mom1_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-d1_mom1_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-d1_mom1_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+d1_mom3_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+d1_mom3_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-d1_mom3_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-d1_mom3_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+d1_mom1_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+d1_mom1_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+d1_mom1_against|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+d1_mom1_against|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-d1_mom1_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-d1_mom1_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-d1_mom1_against|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-d1_mom1_against|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+d1_mom3_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+d1_mom3_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+d1_mom3_against|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+d1_mom3_against|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-d1_mom3_against|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-d1_mom3_against|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-d1_mom3_against|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-d1_mom3_against|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
