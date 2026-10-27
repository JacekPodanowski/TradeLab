# JOB er-strength-keltner | filter | keltner_breakout@v14 | 2026-10-27 08:20 UTC | 150 runs in 765s
Q: Does a stricter or slower efficiency gate lift keltner_breakout v14?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v14 | base | 3Y | 824 | +191.8 | +0.233 ±0.105 | +3.31 | screen ✓ |
| keltner_breakout@v14 | base | 5Y | 1009 | +211.6 | +0.210 ±0.091 | +3.42 | screen ✓ |
| keltner_breakout@v14 | base | 10Y | 1695 | +328.5 | +0.194 ±0.070 | +4.02 | screen ✓ |
| keltner_breakout@v14 | +er04 | 3Y | 785 | +181.2 | +0.231 ±0.108 | +3.16 | screen ✓ |
| keltner_breakout@v14 | +er04 | 5Y | 963 | +198.1 | +0.206 ±0.094 | +3.24 | screen ✓ |
| keltner_breakout@v14 | +er04 | 10Y | 1616 | +326.4 | +0.202 ±0.072 | +4.06 | screen ✓ |
| keltner_breakout@v14 | -er04 | 3Y | 101 | -9.7 | -0.096 | -0.63 |  |
| keltner_breakout@v14 | -er04 | 5Y | 116 | -8.6 | -0.074 | -0.52 |  |
| keltner_breakout@v14 | -er04 | 10Y | 181 | -15.8 | -0.087 ±0.180 | -0.77 |  |
| keltner_breakout@v14 | +erl03 | 3Y | 745 | +155.2 | +0.208 ±0.109 | +2.84 | screen ✓ |
| keltner_breakout@v14 | +erl03 | 5Y | 910 | +166.9 | +0.183 ±0.095 | +2.86 | screen ✓ |
| keltner_breakout@v14 | +erl03 | 10Y | 1513 | +278.9 | +0.184 ±0.074 | +3.63 | screen ✓ |
| keltner_breakout@v14 | -erl03 | 3Y | 136 | +38.7 | +0.285 ±0.248 | +1.88 | screen ✓ |
| keltner_breakout@v14 | -erl03 | 5Y | 165 | +47.3 | +0.287 ±0.225 | +2.09 | screen ✓ |
| keltner_breakout@v14 | -erl03 | 10Y | 299 | +39.8 | +0.133 ±0.154 | +1.40 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v14 | base | BTCUSD | H1 | 3Y | 130 | +41.0 | +0.316 ±0.325 | 1.652 | 12.6 |  |
| keltner_breakout@v14 | base | BTCUSD | H1 | 5Y | 155 | +53.7 | +0.347 ±0.290 | 1.717 | 12.6 |  |
| keltner_breakout@v14 | base | BTCUSD | H1 | 10Y | 229 | +82.9 | +0.362 ±0.244 | 1.736 | 12.6 | ! |
| keltner_breakout@v14 | base | BTCUSD | H4 | 3Y | 43 | +32.1 | +0.747 ±0.582 | 2.498 | 3.3 | n<100 |
| keltner_breakout@v14 | base | BTCUSD | H4 | 5Y | 56 | +32.0 | +0.572 ±0.475 | 2.118 | 5.1 | n<100 |
| keltner_breakout@v14 | base | BTCUSD | H4 | 10Y | 91 | +47.4 | +0.520 ±0.348 | 2.061 | 8.4 | n<100 ! |
| keltner_breakout@v14 | base | XAUUSD | H1 | 3Y | 172 | +39.6 | +0.230 ±0.202 | 1.515 | 14.0 |  |
| keltner_breakout@v14 | base | XAUUSD | H1 | 5Y | 181 | +34.6 | +0.191 ±0.195 | 1.412 | 14.0 |  |
| keltner_breakout@v14 | base | XAUUSD | H1 | 10Y | 280 | +69.9 | +0.250 ±0.178 | 1.515 | 15.2 |  |
| keltner_breakout@v14 | base | XAUUSD | H4 | 3Y | 74 | +15.5 | +0.209 ±0.257 | 1.616 | 7.6 | n<100 |
| keltner_breakout@v14 | base | XAUUSD | H4 | 5Y | 76 | +13.4 | +0.177 ±0.253 | 1.496 | 7.6 | n<100 |
| keltner_breakout@v14 | base | XAUUSD | H4 | 10Y | 108 | +29.0 | +0.269 ±0.252 | 1.685 | 8.0 |  |
| keltner_breakout@v14 | base | NAS100 | H1 | 3Y | 151 | +20.0 | +0.132 ±0.255 | 1.241 | 21.2 |  |
| keltner_breakout@v14 | base | NAS100 | H1 | 5Y | 201 | +37.7 | +0.188 ±0.214 | 1.356 | 21.2 |  |
| keltner_breakout@v14 | base | NAS100 | H1 | 10Y | 374 | +54.3 | +0.145 ±0.143 | 1.288 | 21.2 |  |
| keltner_breakout@v14 | base | NAS100 | H4 | 3Y | 55 | +6.0 | +0.110 ±0.281 | 1.245 | 9.0 | n<100 |
| keltner_breakout@v14 | base | NAS100 | H4 | 5Y | 71 | +9.2 | +0.130 ±0.238 | 1.318 | 9.0 | n<100 |
| keltner_breakout@v14 | base | NAS100 | H4 | 10Y | 128 | +9.4 | +0.073 ±0.167 | 1.174 | 9.0 |  |
| keltner_breakout@v14 | base | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v14 | base | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v14 | base | XTIUSD | H1 | 10Y | 109 | -25.1 | -0.230 ±0.178 | 0.597 | 25.3 | ! |
| keltner_breakout@v14 | base | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v14 | base | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v14 | base | XTIUSD | H4 | 10Y | 35 | -15.0 | -0.429 ±0.238 | 0.335 | 16.4 | n<100 ! |
| keltner_breakout@v14 | base | GER40 | H1 | 3Y | 139 | +31.8 | +0.228 ±0.274 | 1.443 | 13.7 |  |
| keltner_breakout@v14 | base | GER40 | H1 | 5Y | 179 | +35.4 | +0.198 ±0.226 | 1.391 | 13.7 |  |
| keltner_breakout@v14 | base | GER40 | H1 | 10Y | 251 | +61.1 | +0.243 ±0.192 | 1.477 | 13.7 |  |
| keltner_breakout@v14 | base | GER40 | H4 | 3Y | 55 | +7.3 | +0.134 ±0.320 | 1.268 | 7.7 | n<100 |
| keltner_breakout@v14 | base | GER40 | H4 | 5Y | 68 | +4.3 | +0.063 ±0.270 | 1.125 | 7.7 | n<100 |
| keltner_breakout@v14 | base | GER40 | H4 | 10Y | 90 | +14.7 | +0.164 ±0.234 | 1.363 | 7.7 | n<100 |
| keltner_breakout@v14 | +er04 | BTCUSD | H1 | 3Y | 126 | +44.0 | +0.349 ±0.332 | 1.743 | 12.6 |  |
| keltner_breakout@v14 | +er04 | BTCUSD | H1 | 5Y | 150 | +49.2 | +0.328 ±0.295 | 1.679 | 12.6 |  |
| keltner_breakout@v14 | +er04 | BTCUSD | H1 | 10Y | 222 | +79.6 | +0.358 ±0.248 | 1.731 | 12.6 | ! |
| keltner_breakout@v14 | +er04 | BTCUSD | H4 | 3Y | 41 | +30.3 | +0.738 ±0.610 | 2.398 | 3.9 | n<100 |
| keltner_breakout@v14 | +er04 | BTCUSD | H4 | 5Y | 54 | +30.2 | +0.559 ±0.492 | 2.046 | 5.1 | n<100 |
| keltner_breakout@v14 | +er04 | BTCUSD | H4 | 10Y | 88 | +44.8 | +0.509 ±0.354 | 2.023 | 7.4 | n<100 ! |
| keltner_breakout@v14 | +er04 | XAUUSD | H1 | 3Y | 165 | +27.9 | +0.169 ±0.208 | 1.358 | 14.2 |  |
| keltner_breakout@v14 | +er04 | XAUUSD | H1 | 5Y | 173 | +23.9 | +0.138 ±0.201 | 1.284 | 15.5 |  |
| keltner_breakout@v14 | +er04 | XAUUSD | H1 | 10Y | 268 | +58.0 | +0.216 ±0.184 | 1.431 | 16.7 |  |
| keltner_breakout@v14 | +er04 | XAUUSD | H4 | 3Y | 72 | +15.4 | +0.214 ±0.264 | 1.625 | 7.3 | n<100 |
| keltner_breakout@v14 | +er04 | XAUUSD | H4 | 5Y | 74 | +13.4 | +0.181 ±0.259 | 1.502 | 7.3 | n<100 |
| keltner_breakout@v14 | +er04 | XAUUSD | H4 | 10Y | 103 | +31.9 | +0.309 ±0.260 | 1.826 | 7.3 |  |
| keltner_breakout@v14 | +er04 | NAS100 | H1 | 3Y | 140 | +18.7 | +0.134 ±0.265 | 1.241 | 17.8 |  |
| keltner_breakout@v14 | +er04 | NAS100 | H1 | 5Y | 188 | +38.2 | +0.203 ±0.221 | 1.386 | 17.8 |  |
| keltner_breakout@v14 | +er04 | NAS100 | H1 | 10Y | 353 | +53.5 | +0.152 ±0.147 | 1.3 | 17.8 |  |
| keltner_breakout@v14 | +er04 | NAS100 | H4 | 3Y | 50 | +5.9 | +0.118 ±0.307 | 1.248 | 8.2 | n<100 |
| keltner_breakout@v14 | +er04 | NAS100 | H4 | 5Y | 65 | +9.0 | +0.138 ±0.258 | 1.321 | 8.2 | n<100 |
| keltner_breakout@v14 | +er04 | NAS100 | H4 | 10Y | 121 | +10.1 | +0.084 ±0.175 | 1.195 | 8.2 |  |
| keltner_breakout@v14 | +er04 | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v14 | +er04 | XTIUSD | H1 | 5Y | 18 | -6.1 | -0.340 ±0.306 | 0.338 | 7.2 | n<100 |
| keltner_breakout@v14 | +er04 | XTIUSD | H1 | 10Y | 102 | -20.0 | -0.196 ±0.189 | 0.65 | 20.2 | ! |
| keltner_breakout@v14 | +er04 | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v14 | +er04 | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v14 | +er04 | XTIUSD | H4 | 10Y | 33 | -14.8 | -0.450 ±0.247 | 0.321 | 16.2 | n<100 ! |
| keltner_breakout@v14 | +er04 | GER40 | H1 | 3Y | 134 | +30.6 | +0.228 ±0.279 | 1.445 | 17.4 |  |
| keltner_breakout@v14 | +er04 | GER40 | H1 | 5Y | 172 | +36.3 | +0.211 ±0.230 | 1.424 | 17.4 |  |
| keltner_breakout@v14 | +er04 | GER40 | H1 | 10Y | 239 | +66.2 | +0.277 ±0.199 | 1.556 | 17.4 |  |
| keltner_breakout@v14 | +er04 | GER40 | H4 | 3Y | 52 | +9.9 | +0.190 ±0.334 | 1.395 | 6.7 | n<100 |
| keltner_breakout@v14 | +er04 | GER40 | H4 | 5Y | 65 | +6.8 | +0.104 ±0.280 | 1.215 | 6.7 | n<100 |
| keltner_breakout@v14 | +er04 | GER40 | H4 | 10Y | 87 | +17.2 | +0.198 ±0.239 | 1.453 | 6.7 | n<100 |
| keltner_breakout@v14 | -er04 | BTCUSD | H1 | 3Y | 13 | -1.8 | -0.136 ±1.013 | 0.814 | 7.8 | n<100 |
| keltner_breakout@v14 | -er04 | BTCUSD | H1 | 5Y | 18 | +2.8 | +0.154 ±0.854 | 1.249 | 8.8 | n<100 |
| keltner_breakout@v14 | -er04 | BTCUSD | H1 | 10Y | 24 | +5.0 | +0.209 ±0.718 | 1.371 | 8.8 | n<100 ! |
| keltner_breakout@v14 | -er04 | BTCUSD | H4 | 3Y | 4 | +0.3 | +0.081 ±0.905 | 1.24 | 1.3 | n<100 |
| keltner_breakout@v14 | -er04 | BTCUSD | H4 | 5Y | 4 | +0.3 | +0.081 ±0.905 | 1.24 | 1.3 | n<100 |
| keltner_breakout@v14 | -er04 | BTCUSD | H4 | 10Y | 6 | +3.4 | +0.562 ±1.327 | 2.414 | 1.3 | n<100 ! |
| keltner_breakout@v14 | -er04 | XAUUSD | H1 | 3Y | 23 | +4.2 | +0.184 ±0.452 | 1.39 | 4.2 | n<100 |
| keltner_breakout@v14 | -er04 | XAUUSD | H1 | 5Y | 24 | +3.2 | +0.134 ±0.440 | 1.271 | 4.2 | n<100 |
| keltner_breakout@v14 | -er04 | XAUUSD | H1 | 10Y | 36 | +3.9 | +0.109 ±0.333 | 1.242 | 4.2 | n<100 |
| keltner_breakout@v14 | -er04 | XAUUSD | H4 | 3Y | 8 | -4.3 | -0.539 ±0.366 | 0.144 | 4.3 | n<100 |
| keltner_breakout@v14 | -er04 | XAUUSD | H4 | 5Y | 8 | -4.3 | -0.539 ±0.366 | 0.144 | 4.3 | n<100 |
| keltner_breakout@v14 | -er04 | XAUUSD | H4 | 10Y | 14 | -1.9 | -0.136 ±0.682 | 0.789 | 6.4 | n<100 |
| keltner_breakout@v14 | -er04 | NAS100 | H1 | 3Y | 25 | -0.5 | -0.021 ±0.632 | 0.964 | 6.8 | n<100 |
| keltner_breakout@v14 | -er04 | NAS100 | H1 | 5Y | 29 | +0.7 | +0.025 ±0.583 | 1.043 | 6.8 | n<100 |
| keltner_breakout@v14 | -er04 | NAS100 | H1 | 10Y | 42 | -1.2 | -0.029 ±0.440 | 0.95 | 9.9 | n<100 |
| keltner_breakout@v14 | -er04 | NAS100 | H4 | 3Y | 6 | -0.6 | -0.100 ±0.422 | 0.661 | 1.7 | n<100 |
| keltner_breakout@v14 | -er04 | NAS100 | H4 | 5Y | 7 | -0.5 | -0.075 ±0.359 | 0.702 | 1.7 | n<100 |
| keltner_breakout@v14 | -er04 | NAS100 | H4 | 10Y | 11 | -0.8 | -0.071 ±0.285 | 0.719 | 1.7 | n<100 |
| keltner_breakout@v14 | -er04 | XTIUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v14 | -er04 | XTIUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v14 | -er04 | XTIUSD | H1 | 10Y | 9 | -6.1 | -0.679 ±0.252 | 0.0 | 6.1 | n<100 ! |
| keltner_breakout@v14 | -er04 | XTIUSD | H4 | 3Y | 1 | -0.7 | -0.656 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v14 | -er04 | XTIUSD | H4 | 5Y | 1 | -0.7 | -0.656 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v14 | -er04 | XTIUSD | H4 | 10Y | 6 | -2.4 | -0.408 ±0.483 | 0.291 | 2.9 | n<100 ! |
| keltner_breakout@v14 | -er04 | GER40 | H1 | 3Y | 16 | -4.9 | -0.305 ±0.535 | 0.509 | 8.6 | n<100 |
| keltner_breakout@v14 | -er04 | GER40 | H1 | 5Y | 20 | -8.7 | -0.435 ±0.436 | 0.368 | 12.4 | n<100 |
| keltner_breakout@v14 | -er04 | GER40 | H1 | 10Y | 28 | -14.2 | -0.506 ±0.320 | 0.269 | 18.0 | n<100 |
| keltner_breakout@v14 | -er04 | GER40 | H4 | 3Y | 5 | -1.5 | -0.299 ±0.968 | 0.575 | 2.0 | n<100 |
| keltner_breakout@v14 | -er04 | GER40 | H4 | 5Y | 5 | -1.5 | -0.299 ±0.968 | 0.575 | 2.0 | n<100 |
| keltner_breakout@v14 | -er04 | GER40 | H4 | 10Y | 5 | -1.5 | -0.299 ±0.968 | 0.575 | 2.0 | n<100 |
| keltner_breakout@v14 | +erl03 | BTCUSD | H1 | 3Y | 123 | +41.6 | +0.338 ±0.340 | 1.707 | 11.6 |  |
| keltner_breakout@v14 | +erl03 | BTCUSD | H1 | 5Y | 146 | +43.9 | +0.301 ±0.298 | 1.616 | 11.6 |  |
| keltner_breakout@v14 | +erl03 | BTCUSD | H1 | 10Y | 215 | +67.9 | +0.316 ±0.253 | 1.622 | 11.7 | ! |
| keltner_breakout@v14 | +erl03 | BTCUSD | H4 | 3Y | 38 | +32.7 | +0.859 ±0.640 | 2.783 | 3.3 | n<100 |
| keltner_breakout@v14 | +erl03 | BTCUSD | H4 | 5Y | 49 | +33.6 | +0.686 ±0.528 | 2.374 | 4.1 | n<100 |
| keltner_breakout@v14 | +erl03 | BTCUSD | H4 | 10Y | 80 | +47.6 | +0.595 ±0.381 | 2.228 | 7.7 | n<100 ! |
| keltner_breakout@v14 | +erl03 | XAUUSD | H1 | 3Y | 158 | +20.6 | +0.130 ±0.180 | 1.292 | 18.0 |  |
| keltner_breakout@v14 | +erl03 | XAUUSD | H1 | 5Y | 166 | +16.6 | +0.100 ±0.174 | 1.216 | 24.0 |  |
| keltner_breakout@v14 | +erl03 | XAUUSD | H1 | 10Y | 254 | +56.0 | +0.220 ±0.177 | 1.468 | 26.6 |  |
| keltner_breakout@v14 | +erl03 | XAUUSD | H4 | 3Y | 66 | +9.5 | +0.143 ±0.285 | 1.368 | 8.7 | n<100 |
| keltner_breakout@v14 | +erl03 | XAUUSD | H4 | 5Y | 68 | +7.4 | +0.109 ±0.280 | 1.268 | 8.7 | n<100 |
| keltner_breakout@v14 | +erl03 | XAUUSD | H4 | 10Y | 99 | +23.5 | +0.237 ±0.272 | 1.56 | 8.7 | n<100 |
| keltner_breakout@v14 | +erl03 | NAS100 | H1 | 3Y | 127 | +15.3 | +0.120 ±0.280 | 1.22 | 15.2 |  |
| keltner_breakout@v14 | +erl03 | NAS100 | H1 | 5Y | 170 | +29.8 | +0.175 ±0.235 | 1.332 | 15.2 |  |
| keltner_breakout@v14 | +erl03 | NAS100 | H1 | 10Y | 321 | +44.9 | +0.140 ±0.155 | 1.272 | 15.2 |  |
| keltner_breakout@v14 | +erl03 | NAS100 | H4 | 3Y | 50 | -1.0 | -0.021 ±0.270 | 0.957 | 9.0 | n<100 |
| keltner_breakout@v14 | +erl03 | NAS100 | H4 | 5Y | 65 | +2.6 | +0.040 ±0.233 | 1.091 | 9.0 | n<100 |
| keltner_breakout@v14 | +erl03 | NAS100 | H4 | 10Y | 116 | -0.4 | -0.004 ±0.164 | 0.992 | 9.8 |  |
| keltner_breakout@v14 | +erl03 | XTIUSD | H1 | 3Y | 3 | -0.8 | -0.262 ±0.695 | 0.366 | 1.0 | n<100 |
| keltner_breakout@v14 | +erl03 | XTIUSD | H1 | 5Y | 17 | -6.5 | -0.384 ±0.324 | 0.32 | 7.6 | n<100 |
| keltner_breakout@v14 | +erl03 | XTIUSD | H1 | 10Y | 98 | -18.9 | -0.193 ±0.195 | 0.66 | 19.1 | n<100 ! |
| keltner_breakout@v14 | +erl03 | XTIUSD | H4 | 3Y | 2 | -0.7 | -0.360 ±0.028 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v14 | +erl03 | XTIUSD | H4 | 5Y | 4 | -2.7 | -0.686 ±0.309 | 0.0 | 2.7 | n<100 |
| keltner_breakout@v14 | +erl03 | XTIUSD | H4 | 10Y | 28 | -13.9 | -0.497 ±0.247 | 0.258 | 15.3 | n<100 ! |
| keltner_breakout@v14 | +erl03 | GER40 | H1 | 3Y | 128 | +29.8 | +0.233 ±0.293 | 1.443 | 10.5 |  |
| keltner_breakout@v14 | +erl03 | GER40 | H1 | 5Y | 163 | +35.9 | +0.220 ±0.244 | 1.431 | 10.5 |  |
| keltner_breakout@v14 | +erl03 | GER40 | H1 | 10Y | 223 | +59.1 | +0.265 ±0.210 | 1.516 | 10.5 |  |
| keltner_breakout@v14 | +erl03 | GER40 | H4 | 3Y | 50 | +8.4 | +0.168 ±0.339 | 1.352 | 6.8 | n<100 |
| keltner_breakout@v14 | +erl03 | GER40 | H4 | 5Y | 62 | +6.3 | +0.102 ±0.285 | 1.214 | 6.8 | n<100 |
| keltner_breakout@v14 | +erl03 | GER40 | H4 | 10Y | 79 | +13.3 | +0.168 ±0.255 | 1.37 | 6.8 | n<100 |
| keltner_breakout@v14 | -erl03 | BTCUSD | H1 | 3Y | 13 | -4.3 | -0.334 ±0.525 | 0.527 | 6.2 | n<100 |
| keltner_breakout@v14 | -erl03 | BTCUSD | H1 | 5Y | 19 | +8.6 | +0.451 ±0.796 | 1.805 | 6.7 | n<100 |
| keltner_breakout@v14 | -erl03 | BTCUSD | H1 | 10Y | 32 | +8.4 | +0.263 ±0.547 | 1.464 | 6.7 | n<100 ! |
| keltner_breakout@v14 | -erl03 | BTCUSD | H4 | 3Y | 5 | -0.5 | -0.107 ±1.090 | 0.828 | 2.1 | n<100 |
| keltner_breakout@v14 | -erl03 | BTCUSD | H4 | 5Y | 8 | -2.6 | -0.326 ±0.696 | 0.498 | 4.2 | n<100 |
| keltner_breakout@v14 | -erl03 | BTCUSD | H4 | 10Y | 15 | +1.4 | +0.091 ±0.645 | 1.177 | 4.2 | n<100 ! |
| keltner_breakout@v14 | -erl03 | XAUUSD | H1 | 3Y | 24 | +25.5 | +1.062 ±0.920 | 3.403 | 3.1 | n<100 |
| keltner_breakout@v14 | -erl03 | XAUUSD | H1 | 5Y | 25 | +24.5 | +0.979 ±0.893 | 3.107 | 3.1 | n<100 |
| keltner_breakout@v14 | -erl03 | XAUUSD | H1 | 10Y | 40 | +18.0 | +0.450 ±0.617 | 1.763 | 8.5 | n<100 |
| keltner_breakout@v14 | -erl03 | XAUUSD | H4 | 3Y | 16 | +1.5 | +0.095 ±0.330 | 1.35 | 3.4 | n<100 |
| keltner_breakout@v14 | -erl03 | XAUUSD | H4 | 5Y | 16 | +1.5 | +0.095 ±0.330 | 1.35 | 3.4 | n<100 |
| keltner_breakout@v14 | -erl03 | XAUUSD | H4 | 10Y | 18 | +2.8 | +0.154 ±0.370 | 1.519 | 3.4 | n<100 |
| keltner_breakout@v14 | -erl03 | NAS100 | H1 | 3Y | 38 | +7.4 | +0.195 ±0.498 | 1.36 | 7.5 | n<100 |
| keltner_breakout@v14 | -erl03 | NAS100 | H1 | 5Y | 46 | +10.6 | +0.230 ±0.434 | 1.447 | 7.5 | n<100 |
| keltner_breakout@v14 | -erl03 | NAS100 | H1 | 10Y | 86 | +10.3 | +0.120 ±0.302 | 1.233 | 8.9 | n<100 |
| keltner_breakout@v14 | -erl03 | NAS100 | H4 | 3Y | 11 | +11.6 | +1.051 ±0.720 | 11.917 | 1.0 | n<100 |
| keltner_breakout@v14 | -erl03 | NAS100 | H4 | 5Y | 12 | +11.1 | +0.926 ±0.689 | 8.411 | 1.0 | n<100 |
| keltner_breakout@v14 | -erl03 | NAS100 | H4 | 10Y | 23 | +12.3 | +0.536 ±0.469 | 3.029 | 3.6 | n<100 |
| keltner_breakout@v14 | -erl03 | XTIUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v14 | -erl03 | XTIUSD | H1 | 5Y | 2 | -0.4 | -0.178 ±0.366 | 0.112 | 0.4 | n<100 |
| keltner_breakout@v14 | -erl03 | XTIUSD | H1 | 10Y | 14 | -8.6 | -0.614 ±0.230 | 0.055 | 8.6 | n<100 ! |
| keltner_breakout@v14 | -erl03 | XTIUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v14 | -erl03 | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v14 | -erl03 | XTIUSD | H4 | 10Y | 11 | -3.7 | -0.340 ±0.478 | 0.458 | 6.0 | n<100 ! |
| keltner_breakout@v14 | -erl03 | GER40 | H1 | 3Y | 22 | -1.6 | -0.074 ±0.344 | 0.832 | 6.0 | n<100 |
| keltner_breakout@v14 | -erl03 | GER40 | H1 | 5Y | 29 | -4.2 | -0.145 ±0.286 | 0.686 | 6.0 | n<100 |
| keltner_breakout@v14 | -erl03 | GER40 | H1 | 10Y | 46 | -1.7 | -0.038 ±0.302 | 0.925 | 8.7 | n<100 |
| keltner_breakout@v14 | -erl03 | GER40 | H4 | 3Y | 7 | -0.8 | -0.112 ±0.714 | 0.787 | 2.7 | n<100 |
| keltner_breakout@v14 | -erl03 | GER40 | H4 | 5Y | 8 | -1.8 | -0.224 ±0.645 | 0.618 | 3.7 | n<100 |
| keltner_breakout@v14 | -erl03 | GER40 | H4 | 10Y | 14 | +0.7 | +0.049 ±0.469 | 1.115 | 3.7 | n<100 |

Data warnings:
- keltner_breakout@v14|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|+er04|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|+er04|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|+er04|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|+er04|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|-er04|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|-er04|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|-er04|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|-er04|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|+erl03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|+erl03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|+erl03|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|+erl03|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|-erl03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|-erl03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|-erl03|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|-erl03|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
