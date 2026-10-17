# JOB trend-mood-gate | filter | keltner_breakout@v9, supertrend_ema200_trend@v12 | 2026-10-17 08:46 UTC | 140 runs in 636s
Q: Do keltner_breakout v9's and supertrend v12's entries in extreme fear or in greed earn differently?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 3Y | 981 | +201.4 | +0.205 ±0.095 | +3.13 | screen ✓ |
| keltner_breakout@v9 | base | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v9 | +mood_not_extreme_fear | 3Y | 894 | +188.7 | +0.211 ±0.100 | +3.04 | screen ✓ |
| keltner_breakout@v9 | +mood_not_extreme_fear | 5Y | 1090 | +153.9 | +0.141 ±0.086 | +2.37 | screen ✓ |
| keltner_breakout@v9 | -mood_not_extreme_fear | 3Y | 92 | +7.6 | +0.083 ±0.297 | +0.44 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | 5Y | 134 | +17.5 | +0.130 ±0.235 | +0.89 | screen ✓ |
| keltner_breakout@v9 | +mood_greed | 3Y | 483 | +77.9 | +0.161 | +1.85 |  |
| keltner_breakout@v9 | +mood_greed | 5Y | 535 | +64.4 | +0.120 ±0.130 | +1.48 | screen ✓ |
| keltner_breakout@v9 | -mood_greed | 3Y | 519 | +123.2 | +0.237 ±0.124 | +2.50 | screen ✓ |
| keltner_breakout@v9 | -mood_greed | 5Y | 699 | +116.1 | +0.166 ±0.101 | +2.21 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 3Y | 468 | +115.7 | +0.247 ±0.121 | +3.24 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | 3Y | 428 | +101.8 | +0.238 ±0.129 | +2.93 | screen ✓ |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | 5Y | 591 | +110.9 | +0.188 ±0.103 | +2.86 | screen ✓ |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | 3Y | 40 | +13.9 | +0.348 | +1.61 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | 5Y | 81 | +3.2 | +0.039 ±0.192 | +0.31 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | 3Y | 215 | +43.4 | +0.202 ±0.166 | +1.96 | screen ✓ |
| supertrend_ema200_trend@v12 | +mood_greed | 5Y | 263 | +55.1 | +0.210 ±0.151 | +2.21 | screen ✓ |
| supertrend_ema200_trend@v12 | -mood_greed | 3Y | 253 | +72.3 | +0.286 ±0.174 | +2.60 | screen ✓ |
| supertrend_ema200_trend@v12 | -mood_greed | 5Y | 409 | +58.9 | +0.144 ±0.119 | +1.90 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | BTCUSD | H1 | 3Y | 164 | +34.5 | +0.210 ±0.267 | 1.427 | 14.8 |  |
| keltner_breakout@v9 | base | BTCUSD | H1 | 5Y | 172 | +30.6 | +0.178 ±0.256 | 1.357 | 14.8 |  |
| keltner_breakout@v9 | base | BTCUSD | H4 | 3Y | 49 | +34.0 | +0.693 ±0.563 | 2.295 | 3.6 | n<100 |
| keltner_breakout@v9 | base | BTCUSD | H4 | 5Y | 50 | +33.6 | +0.671 ±0.552 | 2.259 | 3.6 | n<100 |
| keltner_breakout@v9 | base | XAUUSD | H1 | 3Y | 193 | +30.5 | +0.158 ±0.187 | 1.332 | 19.0 |  |
| keltner_breakout@v9 | base | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H4 | 3Y | 79 | +12.8 | +0.162 ±0.245 | 1.45 | 6.9 | n<100 |
| keltner_breakout@v9 | base | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v9 | base | NAS100 | H1 | 3Y | 178 | +23.5 | +0.132 ±0.229 | 1.243 | 22.6 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 5Y | 241 | +46.5 | +0.193 ±0.191 | 1.37 | 22.6 |  |
| keltner_breakout@v9 | base | NAS100 | H4 | 3Y | 64 | +5.6 | +0.087 ±0.254 | 1.193 | 9.8 | n<100 |
| keltner_breakout@v9 | base | NAS100 | H4 | 5Y | 84 | +9.2 | +0.110 ±0.211 | 1.271 | 9.8 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H1 | 3Y | 31 | +0.7 | +0.024 ±0.400 | 1.051 | 5.8 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H4 | 3Y | 11 | +13.6 | +1.239 ±1.559 | 5.805 | 1.6 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v9 | base | GER40 | H1 | 3Y | 155 | +35.4 | +0.229 ±0.258 | 1.444 | 14.5 |  |
| keltner_breakout@v9 | base | GER40 | H1 | 5Y | 162 | +38.3 | +0.236 ±0.251 | 1.462 | 14.5 |  |
| keltner_breakout@v9 | base | GER40 | H4 | 3Y | 57 | +10.7 | +0.188 ±0.325 | 1.38 | 7.8 | n<100 |
| keltner_breakout@v9 | base | GER40 | H4 | 5Y | 59 | +11.7 | +0.199 ±0.315 | 1.415 | 7.8 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | BTCUSD | H1 | 3Y | 145 | +29.5 | +0.203 ±0.286 | 1.408 | 20.9 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | BTCUSD | H1 | 5Y | 152 | +26.6 | +0.175 ±0.274 | 1.348 | 20.9 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | BTCUSD | H4 | 3Y | 47 | +21.8 | +0.463 ±0.518 | 1.829 | 3.6 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | BTCUSD | H4 | 5Y | 48 | +21.4 | +0.445 ±0.508 | 1.801 | 3.6 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | XAUUSD | H1 | 3Y | 173 | +22.9 | +0.132 ±0.191 | 1.279 | 17.9 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | XAUUSD | H1 | 5Y | 218 | +2.0 | +0.009 ±0.162 | 1.018 | 36.2 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | XAUUSD | H4 | 3Y | 72 | +12.9 | +0.179 ±0.267 | 1.473 | 6.8 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | XAUUSD | H4 | 5Y | 83 | +11.8 | +0.142 ±0.245 | 1.352 | 8.9 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | NAS100 | H1 | 3Y | 160 | +27.0 | +0.169 ±0.249 | 1.315 | 16.8 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | NAS100 | H1 | 5Y | 214 | +33.1 | +0.155 ±0.204 | 1.292 | 16.8 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | NAS100 | H4 | 3Y | 62 | +6.5 | +0.105 ±0.260 | 1.236 | 8.8 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | NAS100 | H4 | 5Y | 77 | +8.5 | +0.110 ±0.228 | 1.26 | 8.8 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | XTIUSD | H1 | 3Y | 27 | +1.7 | +0.063 ±0.454 | 1.132 | 5.8 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | XTIUSD | H1 | 5Y | 74 | -15.2 | -0.205 ±0.247 | 0.663 | 23.5 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | XTIUSD | H4 | 3Y | 9 | +14.4 | +1.602 ±1.862 | 8.053 | 1.6 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | XTIUSD | H4 | 5Y | 16 | +9.9 | +0.622 ±1.152 | 2.232 | 4.5 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | GER40 | H1 | 3Y | 144 | +39.2 | +0.272 ±0.276 | 1.525 | 13.3 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | GER40 | H1 | 5Y | 151 | +42.1 | +0.279 ±0.267 | 1.541 | 13.3 |  |
| keltner_breakout@v9 | +mood_not_extreme_fear | GER40 | H4 | 3Y | 55 | +12.7 | +0.231 ±0.333 | 1.487 | 5.7 | n<100 |
| keltner_breakout@v9 | +mood_not_extreme_fear | GER40 | H4 | 5Y | 57 | +13.8 | +0.241 ±0.322 | 1.523 | 5.7 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | BTCUSD | H1 | 3Y | 19 | +5.0 | +0.264 ±0.776 | 1.593 | 3.9 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | BTCUSD | H1 | 5Y | 20 | +4.0 | +0.200 ±0.743 | 1.423 | 3.9 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | BTCUSD | H4 | 3Y | 3 | +11.1 | +3.713 ±3.928 | 11.807 | 1.0 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | BTCUSD | H4 | 5Y | 3 | +11.1 | +3.713 ±3.928 | 11.807 | 1.0 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XAUUSD | H1 | 3Y | 21 | +6.6 | +0.315 ±0.709 | 1.614 | 4.9 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XAUUSD | H1 | 5Y | 29 | +2.5 | +0.085 ±0.548 | 1.147 | 10.8 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XAUUSD | H4 | 3Y | 8 | -1.1 | -0.138 ±0.364 | 0.515 | 1.1 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XAUUSD | H4 | 5Y | 11 | -4.1 | -0.376 ±0.329 | 0.221 | 4.1 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | NAS100 | H1 | 3Y | 19 | -4.5 | -0.238 ±0.442 | 0.616 | 6.1 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | NAS100 | H1 | 5Y | 33 | +9.3 | +0.281 ±0.446 | 1.549 | 6.7 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | NAS100 | H4 | 3Y | 2 | -1.0 | -0.487 ±0.845 | 0.027 | 1.0 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | NAS100 | H4 | 5Y | 7 | +0.7 | +0.105 ±0.441 | 1.508 | 1.0 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XTIUSD | H1 | 3Y | 4 | -1.0 | -0.245 ±0.492 | 0.316 | 1.2 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XTIUSD | H1 | 5Y | 13 | +2.3 | +0.176 ±0.605 | 1.509 | 2.4 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XTIUSD | H4 | 3Y | 2 | -0.8 | -0.396 ±0.030 | 0.0 | 0.8 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | XTIUSD | H4 | 5Y | 4 | -1.5 | -0.369 ±0.457 | 0.186 | 1.8 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | GER40 | H1 | 3Y | 12 | -4.8 | -0.399 ±0.310 | 0.224 | 4.8 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | GER40 | H1 | 5Y | 12 | -4.8 | -0.399 ±0.310 | 0.224 | 4.8 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | GER40 | H4 | 3Y | 2 | -2.0 | -1.007 ±0.010 | 0.0 | 2.0 | n<100 |
| keltner_breakout@v9 | -mood_not_extreme_fear | GER40 | H4 | 5Y | 2 | -2.0 | -1.007 ±0.010 | 0.0 | 2.0 | n<100 |
| keltner_breakout@v9 | +mood_greed | BTCUSD | H1 | 3Y | 80 | +38.4 | +0.480 ±0.478 | 1.965 | 13.3 | n<100 |
| keltner_breakout@v9 | +mood_greed | BTCUSD | H1 | 5Y | 80 | +38.4 | +0.480 ±0.478 | 1.965 | 13.3 | n<100 |
| keltner_breakout@v9 | +mood_greed | BTCUSD | H4 | 3Y | 30 | +14.7 | +0.491 ±0.667 | 1.844 | 3.7 | n<100 |
| keltner_breakout@v9 | +mood_greed | BTCUSD | H4 | 5Y | 30 | +14.7 | +0.491 ±0.667 | 1.844 | 3.7 | n<100 |
| keltner_breakout@v9 | +mood_greed | XAUUSD | H1 | 3Y | 96 | -1.5 | -0.015 ±0.216 | 0.97 | 21.2 | n<100 |
| keltner_breakout@v9 | +mood_greed | XAUUSD | H1 | 5Y | 102 | -4.8 | -0.047 ±0.205 | 0.908 | 24.4 |  |
| keltner_breakout@v9 | +mood_greed | XAUUSD | H4 | 3Y | 39 | -1.2 | -0.032 ±0.342 | 0.929 | 6.6 | n<100 |
| keltner_breakout@v9 | +mood_greed | XAUUSD | H4 | 5Y | 41 | -2.2 | -0.053 ±0.328 | 0.883 | 7.5 | n<100 |
| keltner_breakout@v9 | +mood_greed | NAS100 | H1 | 3Y | 92 | -2.3 | -0.025 ±0.309 | 0.96 | 11.5 | n<100 |
| keltner_breakout@v9 | +mood_greed | NAS100 | H1 | 5Y | 104 | +0.7 | +0.007 ±0.288 | 1.012 | 11.5 |  |
| keltner_breakout@v9 | +mood_greed | NAS100 | H4 | 3Y | 36 | +1.4 | +0.039 ±0.356 | 1.08 | 6.6 | n<100 |
| keltner_breakout@v9 | +mood_greed | NAS100 | H4 | 5Y | 38 | +5.3 | +0.139 ±0.363 | 1.301 | 6.6 | n<100 |
| keltner_breakout@v9 | +mood_greed | XTIUSD | H1 | 3Y | 7 | -3.5 | -0.496 ±0.492 | 0.237 | 4.5 | n<100 |
| keltner_breakout@v9 | +mood_greed | XTIUSD | H1 | 5Y | 31 | -14.1 | -0.455 ±0.313 | 0.374 | 15.1 | n<100 |
| keltner_breakout@v9 | +mood_greed | XTIUSD | H4 | 3Y | 1 | +2.8 | +2.762 | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mood_greed | XTIUSD | H4 | 5Y | 4 | -0.2 | -0.057 ±1.546 | 0.924 | 3.0 | n<100 |
| keltner_breakout@v9 | +mood_greed | GER40 | H1 | 3Y | 73 | +23.8 | +0.327 ±0.417 | 1.635 | 7.6 | n<100 |
| keltner_breakout@v9 | +mood_greed | GER40 | H1 | 5Y | 76 | +21.3 | +0.281 ±0.403 | 1.532 | 7.6 | n<100 |
| keltner_breakout@v9 | +mood_greed | GER40 | H4 | 3Y | 29 | +5.2 | +0.181 ±0.461 | 1.387 | 4.2 | n<100 |
| keltner_breakout@v9 | +mood_greed | GER40 | H4 | 5Y | 29 | +5.2 | +0.181 ±0.461 | 1.387 | 4.2 | n<100 |
| keltner_breakout@v9 | -mood_greed | BTCUSD | H1 | 3Y | 85 | -2.6 | -0.030 ±0.247 | 0.937 | 12.3 | n<100 |
| keltner_breakout@v9 | -mood_greed | BTCUSD | H1 | 5Y | 93 | -6.5 | -0.070 ±0.231 | 0.859 | 14.2 | n<100 |
| keltner_breakout@v9 | -mood_greed | BTCUSD | H4 | 3Y | 20 | +18.4 | +0.918 ±0.971 | 2.91 | 2.3 | n<100 |
| keltner_breakout@v9 | -mood_greed | BTCUSD | H4 | 5Y | 21 | +18.0 | +0.855 ±0.929 | 2.79 | 2.6 | n<100 |
| keltner_breakout@v9 | -mood_greed | XAUUSD | H1 | 3Y | 102 | +32.0 | +0.314 ±0.291 | 1.716 | 7.7 |  |
| keltner_breakout@v9 | -mood_greed | XAUUSD | H1 | 5Y | 148 | +11.4 | +0.077 ±0.221 | 1.147 | 25.3 |  |
| keltner_breakout@v9 | -mood_greed | XAUUSD | H4 | 3Y | 45 | +13.9 | +0.309 ±0.319 | 2.062 | 3.9 | n<100 |
| keltner_breakout@v9 | -mood_greed | XAUUSD | H4 | 5Y | 57 | +10.7 | +0.188 ±0.282 | 1.501 | 6.7 | n<100 |
| keltner_breakout@v9 | -mood_greed | NAS100 | H1 | 3Y | 90 | +26.6 | +0.295 ±0.327 | 1.643 | 14.5 | n<100 |
| keltner_breakout@v9 | -mood_greed | NAS100 | H1 | 5Y | 142 | +45.5 | +0.321 ±0.247 | 1.687 | 14.5 |  |
| keltner_breakout@v9 | -mood_greed | NAS100 | H4 | 3Y | 28 | +4.1 | +0.148 ±0.362 | 1.371 | 5.1 | n<100 |
| keltner_breakout@v9 | -mood_greed | NAS100 | H4 | 5Y | 46 | +4.0 | +0.086 ±0.247 | 1.239 | 5.1 | n<100 |
| keltner_breakout@v9 | -mood_greed | XTIUSD | H1 | 3Y | 25 | +3.2 | +0.126 ±0.475 | 1.288 | 3.8 | n<100 |
| keltner_breakout@v9 | -mood_greed | XTIUSD | H1 | 5Y | 56 | +1.2 | +0.021 ±0.306 | 1.043 | 10.5 | n<100 |
| keltner_breakout@v9 | -mood_greed | XTIUSD | H4 | 3Y | 10 | +10.9 | +1.087 ±1.701 | 4.831 | 1.6 | n<100 |
| keltner_breakout@v9 | -mood_greed | XTIUSD | H4 | 5Y | 16 | +8.7 | +0.544 ±1.113 | 2.261 | 3.7 | n<100 |
| keltner_breakout@v9 | -mood_greed | GER40 | H1 | 3Y | 84 | +11.3 | +0.134 ±0.310 | 1.261 | 12.3 | n<100 |
| keltner_breakout@v9 | -mood_greed | GER40 | H1 | 5Y | 88 | +16.7 | +0.190 ±0.305 | 1.38 | 12.3 | n<100 |
| keltner_breakout@v9 | -mood_greed | GER40 | H4 | 3Y | 30 | +5.5 | +0.182 ±0.436 | 1.368 | 5.7 | n<100 |
| keltner_breakout@v9 | -mood_greed | GER40 | H4 | 5Y | 32 | +6.5 | +0.203 ±0.412 | 1.433 | 5.7 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 3Y | 163 | +31.6 | +0.194 ±0.218 | 1.473 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 3Y | 156 | +27.6 | +0.177 ±0.167 | 1.443 | 9.5 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 3Y | 83 | +33.4 | +0.403 ±0.288 | 2.253 | 6.1 | n<100 |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | BTCUSD | H1 | 3Y | 148 | +28.4 | +0.192 ±0.236 | 1.455 | 7.1 |  |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | BTCUSD | H1 | 5Y | 182 | +43.3 | +0.238 ±0.213 | 1.597 | 7.1 |  |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | BTCUSD | H4 | 3Y | 65 | +22.8 | +0.351 ±0.406 | 1.98 | 4.0 | n<100 |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | BTCUSD | H4 | 5Y | 83 | +23.2 | +0.280 ±0.337 | 1.731 | 8.0 | n<100 |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | XAUUSD | H1 | 3Y | 140 | +23.2 | +0.166 ±0.177 | 1.413 | 9.5 |  |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | XAUUSD | H1 | 5Y | 215 | +16.1 | +0.075 ±0.133 | 1.182 | 20.3 |  |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | XAUUSD | H4 | 3Y | 75 | +27.4 | +0.365 ±0.307 | 2.104 | 6.1 | n<100 |
| supertrend_ema200_trend@v12 | +mood_not_extreme_fear | XAUUSD | H4 | 5Y | 111 | +28.3 | +0.255 ±0.223 | 1.758 | 7.8 |  |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | BTCUSD | H1 | 3Y | 15 | +3.2 | +0.212 ±0.450 | 1.728 | 1.7 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | BTCUSD | H1 | 5Y | 24 | -1.1 | -0.045 ±0.313 | 0.88 | 4.3 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | BTCUSD | H4 | 3Y | 1 | +0.4 | +0.389 | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | BTCUSD | H4 | 5Y | 6 | -1.6 | -0.266 ±0.329 | 0.231 | 2.0 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | XAUUSD | H1 | 3Y | 16 | +4.3 | +0.271 ±0.542 | 1.73 | 3.6 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | XAUUSD | H1 | 5Y | 35 | +3.3 | +0.094 ±0.303 | 1.257 | 4.7 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | XAUUSD | H4 | 3Y | 8 | +6.0 | +0.751 ±0.853 | 4.263 | 0.9 | n<100 |
| supertrend_ema200_trend@v12 | -mood_not_extreme_fear | XAUUSD | H4 | 5Y | 16 | +2.6 | +0.162 ±0.537 | 1.38 | 5.0 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | BTCUSD | H1 | 3Y | 75 | +17.6 | +0.234 ±0.326 | 1.599 | 5.3 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | BTCUSD | H1 | 5Y | 90 | +35.4 | +0.393 ±0.324 | 2.075 | 5.3 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | BTCUSD | H4 | 3Y | 38 | +11.0 | +0.289 ±0.407 | 1.836 | 3.9 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | BTCUSD | H4 | 5Y | 42 | +9.2 | +0.218 ±0.375 | 1.591 | 5.4 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | XAUUSD | H1 | 3Y | 71 | +4.8 | +0.068 ±0.218 | 1.166 | 7.9 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | XAUUSD | H1 | 5Y | 91 | +0.8 | +0.008 ±0.182 | 1.02 | 13.3 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | XAUUSD | H4 | 3Y | 31 | +10.1 | +0.325 ±0.461 | 1.927 | 4.2 | n<100 |
| supertrend_ema200_trend@v12 | +mood_greed | XAUUSD | H4 | 5Y | 40 | +9.8 | +0.245 ±0.366 | 1.75 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | -mood_greed | BTCUSD | H1 | 3Y | 88 | +14.0 | +0.159 ±0.295 | 1.374 | 8.2 | n<100 |
| supertrend_ema200_trend@v12 | -mood_greed | BTCUSD | H1 | 5Y | 116 | +6.8 | +0.059 ±0.230 | 1.14 | 10.3 |  |
| supertrend_ema200_trend@v12 | -mood_greed | BTCUSD | H4 | 3Y | 28 | +12.2 | +0.437 ±0.775 | 2.204 | 4.4 | n<100 |
| supertrend_ema200_trend@v12 | -mood_greed | BTCUSD | H4 | 5Y | 47 | +12.5 | +0.266 ±0.499 | 1.679 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | -mood_greed | XAUUSD | H1 | 3Y | 85 | +22.7 | +0.268 ±0.248 | 1.684 | 5.3 | n<100 |
| supertrend_ema200_trend@v12 | -mood_greed | XAUUSD | H1 | 5Y | 159 | +18.6 | +0.117 ±0.160 | 1.293 | 17.6 |  |
| supertrend_ema200_trend@v12 | -mood_greed | XAUUSD | H4 | 3Y | 52 | +23.3 | +0.448 ±0.372 | 2.477 | 7.0 | n<100 |
| supertrend_ema200_trend@v12 | -mood_greed | XAUUSD | H4 | 5Y | 87 | +21.1 | +0.242 ±0.250 | 1.678 | 10.5 | n<100 |
