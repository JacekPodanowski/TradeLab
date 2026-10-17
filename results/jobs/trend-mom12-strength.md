# JOB trend-mom12-strength | filter | keltner_breakout@v9, supertrend_ema200_trend@v12 | 2026-10-17 08:15 UTC | 140 runs in 1343s
Q: Do keltner_breakout v9's and supertrend v12's trend entries earn more when the year's move is large?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v9 | base | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v9 | +mom12_strong | 5Y | 1018 | +182.7 | +0.179 ±0.091 | +2.88 | screen ✓ |
| keltner_breakout@v9 | +mom12_strong | 10Y | 1838 | +278.1 | +0.151 ±0.066 | +3.30 | screen ✓ |
| keltner_breakout@v9 | -mom12_strong | 5Y | 208 | +5.0 | +0.024 ±0.180 | +0.21 |  |
| keltner_breakout@v9 | -mom12_strong | 10Y | 392 | -3.3 | -0.009 ±0.122 | -0.11 |  |
| keltner_breakout@v9 | +mom12_very | 5Y | 617 | +170.6 | +0.277 ±0.121 | +3.41 | screen ✓ |
| keltner_breakout@v9 | +mom12_very | 10Y | 1145 | +248.0 | +0.217 ±0.086 | +3.71 | screen ✓ |
| keltner_breakout@v9 | -mom12_very | 5Y | 609 | +7.6 | +0.012 ±0.106 | +0.16 |  |
| keltner_breakout@v9 | -mom12_very | 10Y | 1084 | +10.8 | +0.010 ±0.077 | +0.18 |  |
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +202.4 | +0.182 ±0.083 | +3.36 | screen ✓ |
| supertrend_ema200_trend@v12 | +mom12_strong | 5Y | 512 | +139.8 | +0.273 ±0.116 | +3.71 | screen ✓ |
| supertrend_ema200_trend@v12 | +mom12_strong | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v12 | -mom12_strong | 5Y | 160 | -25.8 | -0.161 ±0.122 | -2.12 |  |
| supertrend_ema200_trend@v12 | -mom12_strong | 10Y | 299 | -18.0 | -0.060 ±0.113 | -0.86 |  |
| supertrend_ema200_trend@v12 | +mom12_very | 5Y | 377 | +106.0 | +0.281 ±0.136 | +3.28 | screen ✓ |
| supertrend_ema200_trend@v12 | +mom12_very | 10Y | 597 | +152.1 | +0.255 ±0.127 | +3.11 | screen ✓ |
| supertrend_ema200_trend@v12 | -mom12_very | 5Y | 295 | +8.1 | +0.027 ±0.121 | +0.36 |  |
| supertrend_ema200_trend@v12 | -mom12_very | 10Y | 517 | +50.3 | +0.097 ±0.102 | +1.53 | screen ✓ |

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
| keltner_breakout@v9 | +mom12_strong | BTCUSD | H1 | 5Y | 163 | +32.2 | +0.197 ±0.266 | 1.4 | 14.8 |  |
| keltner_breakout@v9 | +mom12_strong | BTCUSD | H1 | 10Y | 275 | +65.3 | +0.237 ±0.208 | 1.47 | 14.8 | ! |
| keltner_breakout@v9 | +mom12_strong | BTCUSD | H4 | 5Y | 49 | +34.6 | +0.705 ±0.561 | 2.348 | 3.6 | n<100 |
| keltner_breakout@v9 | +mom12_strong | BTCUSD | H4 | 10Y | 103 | +53.1 | +0.516 ±0.348 | 2.005 | 5.4 | ! |
| keltner_breakout@v9 | +mom12_strong | XAUUSD | H1 | 5Y | 179 | +34.4 | +0.192 ±0.197 | 1.415 | 14.9 |  |
| keltner_breakout@v9 | +mom12_strong | XAUUSD | H1 | 10Y | 273 | +63.1 | +0.231 ±0.180 | 1.469 | 17.1 |  |
| keltner_breakout@v9 | +mom12_strong | XAUUSD | H4 | 5Y | 79 | +10.9 | +0.138 ±0.234 | 1.385 | 7.7 | n<100 |
| keltner_breakout@v9 | +mom12_strong | XAUUSD | H4 | 10Y | 111 | +22.8 | +0.206 ±0.240 | 1.505 | 10.1 |  |
| keltner_breakout@v9 | +mom12_strong | NAS100 | H1 | 5Y | 215 | +38.6 | +0.179 ±0.205 | 1.341 | 20.9 |  |
| keltner_breakout@v9 | +mom12_strong | NAS100 | H1 | 10Y | 403 | +45.5 | +0.113 ±0.136 | 1.218 | 20.9 |  |
| keltner_breakout@v9 | +mom12_strong | NAS100 | H4 | 5Y | 77 | +7.1 | +0.093 ±0.227 | 1.216 | 10.1 | n<100 |
| keltner_breakout@v9 | +mom12_strong | NAS100 | H4 | 10Y | 137 | +6.4 | +0.047 ±0.165 | 1.106 | 10.1 |  |
| keltner_breakout@v9 | +mom12_strong | XTIUSD | H1 | 5Y | 41 | -11.8 | -0.287 ±0.284 | 0.527 | 16.5 | n<100 |
| keltner_breakout@v9 | +mom12_strong | XTIUSD | H1 | 10Y | 138 | -34.0 | -0.247 ±0.160 | 0.582 | 37.9 | ! |
| keltner_breakout@v9 | +mom12_strong | XTIUSD | H4 | 5Y | 10 | -3.0 | -0.295 ±0.843 | 0.604 | 6.7 | n<100 |
| keltner_breakout@v9 | +mom12_strong | XTIUSD | H4 | 10Y | 45 | -14.6 | -0.325 ±0.265 | 0.482 | 19.7 | n<100 ! |
| keltner_breakout@v9 | +mom12_strong | GER40 | H1 | 5Y | 148 | +33.5 | +0.226 ±0.261 | 1.441 | 13.5 |  |
| keltner_breakout@v9 | +mom12_strong | GER40 | H1 | 10Y | 261 | +57.7 | +0.221 ±0.187 | 1.428 | 13.5 |  |
| keltner_breakout@v9 | +mom12_strong | GER40 | H4 | 5Y | 57 | +6.2 | +0.109 ±0.311 | 1.216 | 7.8 | n<100 |
| keltner_breakout@v9 | +mom12_strong | GER40 | H4 | 10Y | 92 | +12.7 | +0.138 ±0.230 | 1.298 | 8.0 | n<100 |
| keltner_breakout@v9 | -mom12_strong | BTCUSD | H1 | 5Y | 10 | -0.5 | -0.046 ±0.802 | 0.915 | 2.9 | n<100 |
| keltner_breakout@v9 | -mom12_strong | BTCUSD | H1 | 10Y | 13 | -3.7 | -0.285 ±0.644 | 0.574 | 6.2 | n<100 ! |
| keltner_breakout@v9 | -mom12_strong | BTCUSD | H4 | 5Y | 2 | +2.9 | +1.453 ±4.050 | 3.882 | 1.0 | n<100 |
| keltner_breakout@v9 | -mom12_strong | BTCUSD | H4 | 10Y | 2 | +2.9 | +1.453 ±4.050 | 3.882 | 1.0 | n<100 ! |
| keltner_breakout@v9 | -mom12_strong | XAUUSD | H1 | 5Y | 69 | -29.9 | -0.434 ±0.205 | 0.365 | 31.2 | n<100 |
| keltner_breakout@v9 | -mom12_strong | XAUUSD | H1 | 10Y | 116 | -27.8 | -0.240 ±0.198 | 0.619 | 33.9 |  |
| keltner_breakout@v9 | -mom12_strong | XAUUSD | H4 | 5Y | 15 | -0.3 | -0.020 ±0.663 | 0.968 | 5.3 | n<100 |
| keltner_breakout@v9 | -mom12_strong | XAUUSD | H4 | 10Y | 28 | +3.9 | +0.139 ±0.427 | 1.286 | 5.3 | n<100 |
| keltner_breakout@v9 | -mom12_strong | NAS100 | H1 | 5Y | 27 | +7.7 | +0.287 ±0.483 | 1.605 | 3.3 | n<100 |
| keltner_breakout@v9 | -mom12_strong | NAS100 | H1 | 10Y | 67 | -1.9 | -0.029 ±0.265 | 0.946 | 14.7 | n<100 |
| keltner_breakout@v9 | -mom12_strong | NAS100 | H4 | 5Y | 9 | +2.7 | +0.301 ±0.515 | 2.306 | 1.4 | n<100 |
| keltner_breakout@v9 | -mom12_strong | NAS100 | H4 | 10Y | 20 | +1.8 | +0.088 ±0.398 | 1.212 | 3.0 | n<100 |
| keltner_breakout@v9 | -mom12_strong | XTIUSD | H1 | 5Y | 47 | -2.2 | -0.047 ±0.345 | 0.915 | 10.9 | n<100 |
| keltner_breakout@v9 | -mom12_strong | XTIUSD | H1 | 10Y | 53 | +4.2 | +0.079 ±0.342 | 1.157 | 10.9 | n<100 ! |
| keltner_breakout@v9 | -mom12_strong | XTIUSD | H4 | 5Y | 12 | +14.5 | +1.210 ±1.441 | 5.191 | 3.1 | n<100 |
| keltner_breakout@v9 | -mom12_strong | XTIUSD | H4 | 10Y | 16 | +18.1 | +1.134 ±1.079 | 6.238 | 3.1 | n<100 ! |
| keltner_breakout@v9 | -mom12_strong | GER40 | H1 | 5Y | 14 | +4.8 | +0.342 ±0.925 | 1.686 | 3.6 | n<100 |
| keltner_breakout@v9 | -mom12_strong | GER40 | H1 | 10Y | 61 | -4.3 | -0.071 ±0.307 | 0.876 | 10.1 | n<100 |
| keltner_breakout@v9 | -mom12_strong | GER40 | H4 | 5Y | 3 | +5.2 | +1.739 ±1.415 | - | 0.0 | n<100 |
| keltner_breakout@v9 | -mom12_strong | GER40 | H4 | 10Y | 16 | +3.5 | +0.221 ±0.644 | 1.456 | 3.1 | n<100 |
| keltner_breakout@v9 | +mom12_very | BTCUSD | H1 | 5Y | 134 | +40.2 | +0.300 ±0.318 | 1.61 | 13.6 |  |
| keltner_breakout@v9 | +mom12_very | BTCUSD | H1 | 10Y | 240 | +78.5 | +0.327 ±0.234 | 1.659 | 13.6 | ! |
| keltner_breakout@v9 | +mom12_very | BTCUSD | H4 | 5Y | 43 | +32.7 | +0.761 ±0.580 | 2.569 | 3.3 | n<100 |
| keltner_breakout@v9 | +mom12_very | BTCUSD | H4 | 10Y | 93 | +54.4 | +0.585 ±0.362 | 2.209 | 5.4 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | XAUUSD | H1 | 5Y | 100 | +44.3 | +0.443 ±0.262 | 2.181 | 9.4 |  |
| keltner_breakout@v9 | +mom12_very | XAUUSD | H1 | 10Y | 133 | +55.7 | +0.419 ±0.245 | 1.987 | 9.4 |  |
| keltner_breakout@v9 | +mom12_very | XAUUSD | H4 | 5Y | 48 | +10.9 | +0.227 ±0.257 | 1.895 | 3.2 | n<100 |
| keltner_breakout@v9 | +mom12_very | XAUUSD | H4 | 10Y | 58 | +13.3 | +0.229 ±0.281 | 1.75 | 4.3 | n<100 |
| keltner_breakout@v9 | +mom12_very | NAS100 | H1 | 5Y | 148 | +41.6 | +0.281 ±0.272 | 1.533 | 11.4 |  |
| keltner_breakout@v9 | +mom12_very | NAS100 | H1 | 10Y | 269 | +49.8 | +0.185 ±0.185 | 1.345 | 13.2 |  |
| keltner_breakout@v9 | +mom12_very | NAS100 | H4 | 5Y | 56 | +15.1 | +0.270 ±0.276 | 1.785 | 3.1 | n<100 |
| keltner_breakout@v9 | +mom12_very | NAS100 | H4 | 10Y | 97 | +16.9 | +0.174 ±0.210 | 1.427 | 4.9 | n<100 |
| keltner_breakout@v9 | +mom12_very | XTIUSD | H1 | 5Y | 23 | -10.5 | -0.458 ±0.254 | 0.228 | 11.6 | n<100 |
| keltner_breakout@v9 | +mom12_very | XTIUSD | H1 | 10Y | 111 | -26.4 | -0.238 ±0.176 | 0.585 | 26.6 | ! |
| keltner_breakout@v9 | +mom12_very | XTIUSD | H4 | 5Y | 3 | -2.4 | -0.800 ±0.347 | 0.0 | 2.4 | n<100 |
| keltner_breakout@v9 | +mom12_very | XTIUSD | H4 | 10Y | 34 | -13.6 | -0.399 ±0.244 | 0.36 | 14.9 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | GER40 | H1 | 5Y | 45 | +4.2 | +0.094 ±0.411 | 1.183 | 6.9 | n<100 |
| keltner_breakout@v9 | +mom12_very | GER40 | H1 | 10Y | 77 | +21.5 | +0.280 ±0.327 | 1.602 | 6.9 | n<100 |
| keltner_breakout@v9 | +mom12_very | GER40 | H4 | 5Y | 17 | -5.5 | -0.322 ±0.361 | 0.455 | 6.9 | n<100 |
| keltner_breakout@v9 | +mom12_very | GER40 | H4 | 10Y | 33 | -2.1 | -0.065 ±0.301 | 0.862 | 8.2 | n<100 |
| keltner_breakout@v9 | -mom12_very | BTCUSD | H1 | 5Y | 39 | -10.6 | -0.273 ±0.268 | 0.491 | 11.7 | n<100 |
| keltner_breakout@v9 | -mom12_very | BTCUSD | H1 | 10Y | 48 | -19.1 | -0.397 ±0.231 | 0.355 | 20.2 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | BTCUSD | H4 | 5Y | 7 | +0.8 | +0.119 ±1.788 | 1.144 | 3.8 | n<100 |
| keltner_breakout@v9 | -mom12_very | BTCUSD | H4 | 10Y | 11 | -2.2 | -0.204 ±1.139 | 0.747 | 6.9 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | XAUUSD | H1 | 5Y | 146 | -38.8 | -0.265 ±0.185 | 0.577 | 38.8 |  |
| keltner_breakout@v9 | -mom12_very | XAUUSD | H1 | 10Y | 252 | -23.1 | -0.092 ±0.168 | 0.845 | 40.8 |  |
| keltner_breakout@v9 | -mom12_very | XAUUSD | H4 | 5Y | 45 | -2.2 | -0.049 ±0.368 | 0.913 | 12.0 | n<100 |
| keltner_breakout@v9 | -mom12_very | XAUUSD | H4 | 10Y | 80 | +10.7 | +0.134 ±0.302 | 1.255 | 13.3 | n<100 |
| keltner_breakout@v9 | -mom12_very | NAS100 | H1 | 5Y | 99 | +5.8 | +0.059 ±0.234 | 1.114 | 25.4 | n<100 |
| keltner_breakout@v9 | -mom12_very | NAS100 | H1 | 10Y | 209 | -8.3 | -0.040 ±0.143 | 0.922 | 25.4 |  |
| keltner_breakout@v9 | -mom12_very | NAS100 | H4 | 5Y | 29 | -5.8 | -0.201 ±0.284 | 0.609 | 7.7 | n<100 |
| keltner_breakout@v9 | -mom12_very | NAS100 | H4 | 10Y | 59 | -9.2 | -0.157 ±0.200 | 0.677 | 11.8 | n<100 |
| keltner_breakout@v9 | -mom12_very | XTIUSD | H1 | 5Y | 63 | -1.4 | -0.022 ±0.298 | 0.961 | 10.1 | n<100 |
| keltner_breakout@v9 | -mom12_very | XTIUSD | H1 | 10Y | 76 | -1.2 | -0.016 ±0.275 | 0.971 | 10.8 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | XTIUSD | H4 | 5Y | 17 | +10.9 | +0.639 ±1.075 | 2.452 | 5.0 | n<100 |
| keltner_breakout@v9 | -mom12_very | XTIUSD | H4 | 10Y | 24 | +12.5 | +0.523 ±0.776 | 2.33 | 5.0 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | GER40 | H1 | 5Y | 122 | +31.6 | +0.259 ±0.298 | 1.507 | 11.4 |  |
| keltner_breakout@v9 | -mom12_very | GER40 | H1 | 10Y | 250 | +31.7 | +0.127 ±0.183 | 1.236 | 18.7 |  |
| keltner_breakout@v9 | -mom12_very | GER40 | H4 | 5Y | 42 | +17.2 | +0.410 ±0.408 | 1.942 | 4.2 | n<100 |
| keltner_breakout@v9 | -mom12_very | GER40 | H4 | 10Y | 75 | +18.9 | +0.252 ±0.282 | 1.546 | 5.9 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v12 | +mom12_strong | BTCUSD | H1 | 5Y | 193 | +47.3 | +0.245 ±0.204 | 1.629 | 5.6 |  |
| supertrend_ema200_trend@v12 | +mom12_strong | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v12 | +mom12_strong | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_strong | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v12 | +mom12_strong | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v12 | +mom12_strong | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v12 | +mom12_strong | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_strong | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v12 | -mom12_strong | BTCUSD | H1 | 5Y | 13 | -5.1 | -0.391 ±0.248 | 0.198 | 5.4 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_strong | BTCUSD | H1 | 10Y | 24 | -7.0 | -0.290 ±0.257 | 0.382 | 8.2 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_strong | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_strong | BTCUSD | H4 | 10Y | 4 | +3.4 | +0.849 ±1.932 | 2.444 | 1.3 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_strong | XAUUSD | H1 | 5Y | 98 | -19.5 | -0.199 ±0.148 | 0.564 | 23.2 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_strong | XAUUSD | H1 | 10Y | 186 | -11.4 | -0.062 ±0.153 | 0.868 | 23.2 |  |
| supertrend_ema200_trend@v12 | -mom12_strong | XAUUSD | H4 | 5Y | 49 | -1.1 | -0.023 ±0.259 | 0.944 | 8.3 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_strong | XAUUSD | H4 | 10Y | 85 | -3.0 | -0.036 ±0.184 | 0.912 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | BTCUSD | H1 | 5Y | 159 | +31.2 | +0.197 ±0.217 | 1.494 | 6.6 |  |
| supertrend_ema200_trend@v12 | +mom12_very | BTCUSD | H1 | 10Y | 278 | +51.4 | +0.185 ±0.196 | 1.402 | 19.9 | ! |
| supertrend_ema200_trend@v12 | +mom12_very | BTCUSD | H4 | 5Y | 81 | +16.9 | +0.208 ±0.333 | 1.535 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | BTCUSD | H4 | 10Y | 140 | +30.7 | +0.219 ±0.285 | 1.516 | 10.0 | ! |
| supertrend_ema200_trend@v12 | +mom12_very | XAUUSD | H1 | 5Y | 87 | +28.3 | +0.326 ±0.222 | 1.998 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | XAUUSD | H1 | 10Y | 115 | +33.2 | +0.289 ±0.196 | 1.853 | 8.1 |  |
| supertrend_ema200_trend@v12 | +mom12_very | XAUUSD | H4 | 5Y | 50 | +29.5 | +0.590 ±0.374 | 3.646 | 2.1 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | XAUUSD | H4 | 10Y | 64 | +36.9 | +0.576 ±0.424 | 3.239 | 3.2 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | BTCUSD | H1 | 5Y | 47 | +10.9 | +0.232 ±0.415 | 1.6 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | BTCUSD | H1 | 10Y | 73 | +12.9 | +0.177 ±0.324 | 1.443 | 6.5 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | BTCUSD | H4 | 5Y | 8 | +4.8 | +0.597 ±1.013 | 3.043 | 1.6 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | BTCUSD | H4 | 10Y | 17 | +19.2 | +1.129 ±1.010 | 4.082 | 2.2 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | XAUUSD | H1 | 5Y | 163 | -9.0 | -0.055 ±0.141 | 0.876 | 21.4 |  |
| supertrend_ema200_trend@v12 | -mom12_very | XAUUSD | H1 | 10Y | 291 | +9.8 | +0.034 ±0.125 | 1.076 | 21.4 |  |
| supertrend_ema200_trend@v12 | -mom12_very | XAUUSD | H4 | 5Y | 77 | +1.4 | +0.018 ±0.229 | 1.042 | 9.9 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | XAUUSD | H4 | 10Y | 136 | +8.4 | +0.062 ±0.177 | 1.156 | 9.9 |  |

Data warnings:
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+mom12_strong|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+mom12_strong|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+mom12_strong|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-mom12_strong|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-mom12_strong|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-mom12_strong|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+mom12_very|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|+mom12_very|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|+mom12_very|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-mom12_very|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|-mom12_very|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|-mom12_very|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+mom12_strong|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-mom12_strong|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-mom12_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+mom12_very|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-mom12_very|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-mom12_very|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
