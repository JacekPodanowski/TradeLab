# JOB trend-efficiency-supertrend | filter | supertrend_ema200_trend@v13 | 2026-10-25 12:33 UTC | 108 runs in 698s
Q: Do kama's efficiency ratio or the Choppiness Index remove losing breakouts from supertrend_ema200_trend v13?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | 3Y | 436 | +130.0 | +0.298 ±0.127 | +3.70 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 5Y | 555 | +139.3 | +0.251 ±0.108 | +3.65 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v13 | +er03 | 3Y | 231 | +118.4 | +0.513 ±0.194 | +4.14 | screen ✓ |
| supertrend_ema200_trend@v13 | +er03 | 5Y | 297 | +126.2 | +0.425 ±0.165 | +4.09 | screen ✓ |
| supertrend_ema200_trend@v13 | +er03 | 10Y | 440 | +199.3 | +0.453 ±0.162 | +4.32 | screen ✓ |
| supertrend_ema200_trend@v13 | -er03 | 3Y | 214 | +10.4 | +0.048 ±0.150 | +0.52 |  |
| supertrend_ema200_trend@v13 | -er03 | 5Y | 268 | +11.3 | +0.042 ±0.129 | +0.53 |  |
| supertrend_ema200_trend@v13 | -er03 | 10Y | 386 | +23.7 | +0.061 ±0.123 | +0.81 |  |
| supertrend_ema200_trend@v13 | +er05 | 3Y | 88 | +76.8 | +0.873 ±0.397 | +3.35 | n<100 screen ✓ |
| supertrend_ema200_trend@v13 | +er05 | 5Y | 118 | +89.5 | +0.758 ±0.331 | +3.53 | screen ✓ |
| supertrend_ema200_trend@v13 | +er05 | 10Y | 185 | +106.6 | +0.576 ±0.278 | +3.29 | screen ✓ |
| supertrend_ema200_trend@v13 | -er05 | 3Y | 350 | +56.4 | +0.161 ±0.120 | +2.17 | screen ✓ |
| supertrend_ema200_trend@v13 | -er05 | 5Y | 439 | +53.0 | +0.121 ±0.102 | +1.91 | screen ✓ |
| supertrend_ema200_trend@v13 | -er05 | 10Y | 633 | +121.4 | +0.192 ±0.109 | +2.75 | screen ✓ |
| supertrend_ema200_trend@v13 | +chop50 | 3Y | 201 | +59.6 | +0.296 ±0.180 | +2.49 | screen ✓ |
| supertrend_ema200_trend@v13 | +chop50 | 5Y | 264 | +76.9 | +0.291 ±0.158 | +2.81 | screen ✓ |
| supertrend_ema200_trend@v13 | +chop50 | 10Y | 400 | +94.1 | +0.235 ±0.144 | +2.53 | screen ✓ |
| supertrend_ema200_trend@v13 | -chop50 | 3Y | 245 | +72.6 | +0.297 ±0.173 | +2.78 | screen ✓ |
| supertrend_ema200_trend@v13 | -chop50 | 5Y | 302 | +64.0 | +0.212 ±0.145 | +2.38 | screen ✓ |
| supertrend_ema200_trend@v13 | -chop50 | 10Y | 428 | +126.4 | +0.295 ±0.150 | +3.16 | screen ✓ |
| supertrend_ema200_trend@v13 | +chop618 | 3Y | 426 | +130.9 | +0.307 ±0.130 | +3.73 | screen ✓ |
| supertrend_ema200_trend@v13 | +chop618 | 5Y | 542 | +138.7 | +0.256 ±0.110 | +3.64 | screen ✓ |
| supertrend_ema200_trend@v13 | +chop618 | 10Y | 800 | +215.2 | +0.269 ±0.107 | +3.87 | screen ✓ |
| supertrend_ema200_trend@v13 | -chop618 | 3Y | 11 | -1.6 | -0.148 | -0.65 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | 5Y | 14 | -0.1 | -0.009 | -0.03 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | 10Y | 16 | +4.5 | +0.284 ±0.688 | +0.69 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 3Y | 153 | +36.9 | +0.241 ±0.230 | 1.609 | 5.6 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 5Y | 221 | +47.8 | +0.216 ±0.182 | 1.557 | 7.9 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 5Y | 104 | +20.6 | +0.198 ±0.274 | 1.521 | 8.5 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 3Y | 143 | +37.2 | +0.260 ±0.177 | 1.713 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 3Y | 74 | +32.7 | +0.441 ±0.302 | 2.473 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v13 | +er03 | BTCUSD | H1 | 3Y | 84 | +33.2 | +0.395 ±0.360 | 2.006 | 8.6 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | BTCUSD | H1 | 5Y | 125 | +43.0 | +0.344 ±0.275 | 1.932 | 8.6 |  |
| supertrend_ema200_trend@v13 | +er03 | BTCUSD | H1 | 10Y | 178 | +66.4 | +0.373 ±0.275 | 1.876 | 14.6 | ! |
| supertrend_ema200_trend@v13 | +er03 | BTCUSD | H4 | 3Y | 32 | +27.7 | +0.864 ±0.638 | 4.507 | 2.0 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | BTCUSD | H4 | 5Y | 53 | +28.9 | +0.545 ±0.428 | 2.773 | 4.6 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | BTCUSD | H4 | 10Y | 87 | +56.9 | +0.654 ±0.432 | 2.844 | 4.8 | n<100 ! |
| supertrend_ema200_trend@v13 | +er03 | XAUUSD | H1 | 3Y | 72 | +40.4 | +0.562 ±0.280 | 2.791 | 3.1 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | XAUUSD | H1 | 5Y | 75 | +37.7 | +0.502 ±0.275 | 2.486 | 3.8 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | XAUUSD | H1 | 10Y | 110 | +46.2 | +0.420 ±0.222 | 2.249 | 5.1 |  |
| supertrend_ema200_trend@v13 | +er03 | XAUUSD | H4 | 3Y | 43 | +17.2 | +0.399 ±0.390 | 2.335 | 3.4 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | XAUUSD | H4 | 5Y | 44 | +16.7 | +0.379 ±0.382 | 2.253 | 3.9 | n<100 |
| supertrend_ema200_trend@v13 | +er03 | XAUUSD | H4 | 10Y | 65 | +29.8 | +0.459 ±0.413 | 2.498 | 6.0 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | BTCUSD | H1 | 3Y | 76 | +1.1 | +0.014 ±0.242 | 1.034 | 7.4 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | BTCUSD | H1 | 5Y | 104 | +1.6 | +0.015 ±0.203 | 1.035 | 7.4 |  |
| supertrend_ema200_trend@v13 | -er03 | BTCUSD | H1 | 10Y | 158 | +5.9 | +0.038 ±0.211 | 1.08 | 11.0 | ! |
| supertrend_ema200_trend@v13 | -er03 | BTCUSD | H4 | 3Y | 34 | -4.5 | -0.131 ±0.461 | 0.71 | 8.1 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | BTCUSD | H4 | 5Y | 51 | -8.3 | -0.162 ±0.322 | 0.645 | 11.9 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | BTCUSD | H4 | 10Y | 66 | -10.4 | -0.158 ±0.297 | 0.678 | 14.1 | n<100 ! |
| supertrend_ema200_trend@v13 | -er03 | XAUUSD | H1 | 3Y | 73 | -1.7 | -0.024 ±0.200 | 0.942 | 8.4 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | XAUUSD | H1 | 5Y | 79 | +2.7 | +0.034 ±0.198 | 1.086 | 8.5 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | XAUUSD | H1 | 10Y | 112 | +9.7 | +0.087 ±0.180 | 1.225 | 8.5 |  |
| supertrend_ema200_trend@v13 | -er03 | XAUUSD | H4 | 3Y | 31 | +15.5 | +0.500 ±0.485 | 2.663 | 3.0 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | XAUUSD | H4 | 5Y | 34 | +15.3 | +0.451 ±0.449 | 2.46 | 3.0 | n<100 |
| supertrend_ema200_trend@v13 | -er03 | XAUUSD | H4 | 10Y | 50 | +18.5 | +0.370 ±0.378 | 2.125 | 4.8 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | BTCUSD | H1 | 3Y | 27 | +35.9 | +1.329 ±0.942 | 5.569 | 2.0 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | BTCUSD | H1 | 5Y | 45 | +48.0 | +1.067 ±0.656 | 4.832 | 3.8 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | BTCUSD | H1 | 10Y | 71 | +37.8 | +0.533 ±0.470 | 2.217 | 16.9 | n<100 ! |
| supertrend_ema200_trend@v13 | +er05 | BTCUSD | H4 | 3Y | 14 | +14.0 | +1.001 ±1.258 | 4.329 | 1.5 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | BTCUSD | H4 | 5Y | 25 | +15.3 | +0.611 ±0.783 | 2.581 | 3.7 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | BTCUSD | H4 | 10Y | 39 | +36.6 | +0.939 ±0.840 | 3.292 | 3.7 | n<100 ! |
| supertrend_ema200_trend@v13 | +er05 | XAUUSD | H1 | 3Y | 32 | +24.9 | +0.777 ±0.445 | 4.321 | 1.9 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | XAUUSD | H1 | 5Y | 33 | +24.1 | +0.731 ±0.438 | 3.93 | 1.9 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | XAUUSD | H1 | 10Y | 49 | +30.0 | +0.612 ±0.373 | 3.037 | 3.4 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | XAUUSD | H4 | 3Y | 15 | +2.1 | +0.138 ±0.536 | 1.331 | 2.7 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | XAUUSD | H4 | 5Y | 15 | +2.1 | +0.138 ±0.536 | 1.331 | 2.7 | n<100 |
| supertrend_ema200_trend@v13 | +er05 | XAUUSD | H4 | 10Y | 26 | +2.1 | +0.080 ±0.429 | 1.192 | 4.6 | n<100 |
| supertrend_ema200_trend@v13 | -er05 | BTCUSD | H1 | 3Y | 127 | +2.5 | +0.019 ±0.179 | 1.046 | 8.4 |  |
| supertrend_ema200_trend@v13 | -er05 | BTCUSD | H1 | 5Y | 177 | +1.2 | +0.007 ±0.145 | 1.016 | 11.6 |  |
| supertrend_ema200_trend@v13 | -er05 | BTCUSD | H1 | 10Y | 258 | +39.1 | +0.152 ±0.189 | 1.341 | 11.6 | ! |
| supertrend_ema200_trend@v13 | -er05 | BTCUSD | H4 | 3Y | 52 | +9.2 | +0.176 ±0.378 | 1.482 | 4.8 | n<100 |
| supertrend_ema200_trend@v13 | -er05 | BTCUSD | H4 | 5Y | 79 | +5.3 | +0.067 ±0.262 | 1.178 | 10.1 | n<100 |
| supertrend_ema200_trend@v13 | -er05 | BTCUSD | H4 | 10Y | 114 | +9.8 | +0.086 ±0.239 | 1.208 | 10.5 | ! |
| supertrend_ema200_trend@v13 | -er05 | XAUUSD | H1 | 3Y | 112 | +14.1 | +0.126 ±0.184 | 1.316 | 7.4 |  |
| supertrend_ema200_trend@v13 | -er05 | XAUUSD | H1 | 5Y | 120 | +16.5 | +0.138 ±0.179 | 1.345 | 7.6 |  |
| supertrend_ema200_trend@v13 | -er05 | XAUUSD | H1 | 10Y | 172 | +26.2 | +0.152 ±0.150 | 1.402 | 7.6 |  |
| supertrend_ema200_trend@v13 | -er05 | XAUUSD | H4 | 3Y | 59 | +30.6 | +0.519 ±0.354 | 2.919 | 5.9 | n<100 |
| supertrend_ema200_trend@v13 | -er05 | XAUUSD | H4 | 5Y | 63 | +30.0 | +0.476 ±0.335 | 2.702 | 5.9 | n<100 |
| supertrend_ema200_trend@v13 | -er05 | XAUUSD | H4 | 10Y | 89 | +46.3 | +0.520 ±0.345 | 2.809 | 5.9 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | BTCUSD | H1 | 3Y | 75 | +32.8 | +0.438 ±0.366 | 2.262 | 6.0 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | BTCUSD | H1 | 5Y | 115 | +51.4 | +0.447 ±0.284 | 2.356 | 6.0 |  |
| supertrend_ema200_trend@v13 | +chop50 | BTCUSD | H1 | 10Y | 175 | +39.4 | +0.225 ±0.226 | 1.511 | 25.0 | ! |
| supertrend_ema200_trend@v13 | +chop50 | BTCUSD | H4 | 3Y | 33 | +0.9 | +0.027 ±0.351 | 1.069 | 7.2 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | BTCUSD | H4 | 5Y | 48 | +1.5 | +0.032 ±0.300 | 1.077 | 9.6 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | BTCUSD | H4 | 10Y | 72 | +27.5 | +0.382 ±0.459 | 1.876 | 9.6 | n<100 ! |
| supertrend_ema200_trend@v13 | +chop50 | XAUUSD | H1 | 3Y | 65 | +19.6 | +0.301 ±0.251 | 1.882 | 2.8 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | XAUUSD | H1 | 5Y | 71 | +18.6 | +0.262 ±0.242 | 1.716 | 4.2 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | XAUUSD | H1 | 10Y | 104 | +23.9 | +0.230 ±0.203 | 1.643 | 9.6 |  |
| supertrend_ema200_trend@v13 | +chop50 | XAUUSD | H4 | 3Y | 28 | +6.3 | +0.224 ±0.458 | 1.685 | 2.7 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | XAUUSD | H4 | 5Y | 30 | +5.4 | +0.180 ±0.430 | 1.538 | 3.6 | n<100 |
| supertrend_ema200_trend@v13 | +chop50 | XAUUSD | H4 | 10Y | 49 | +3.3 | +0.067 ±0.299 | 1.194 | 8.7 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | BTCUSD | H1 | 3Y | 84 | +5.0 | +0.060 ±0.267 | 1.136 | 7.3 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | BTCUSD | H1 | 5Y | 113 | -3.3 | -0.029 ±0.207 | 0.935 | 12.5 |  |
| supertrend_ema200_trend@v13 | -chop50 | BTCUSD | H1 | 10Y | 161 | +30.6 | +0.190 ±0.272 | 1.419 | 12.5 | ! |
| supertrend_ema200_trend@v13 | -chop50 | BTCUSD | H4 | 3Y | 33 | +22.3 | +0.676 ±0.714 | 3.142 | 4.4 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | BTCUSD | H4 | 5Y | 56 | +19.1 | +0.341 ±0.440 | 1.969 | 6.8 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | BTCUSD | H4 | 10Y | 81 | +19.0 | +0.234 ±0.343 | 1.596 | 6.8 | n<100 ! |
| supertrend_ema200_trend@v13 | -chop50 | XAUUSD | H1 | 3Y | 82 | +18.9 | +0.231 ±0.241 | 1.612 | 6.7 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | XAUUSD | H1 | 5Y | 85 | +21.5 | +0.253 ±0.235 | 1.692 | 6.7 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | XAUUSD | H1 | 10Y | 120 | +31.8 | +0.265 ±0.200 | 1.729 | 6.7 |  |
| supertrend_ema200_trend@v13 | -chop50 | XAUUSD | H4 | 3Y | 46 | +26.4 | +0.573 ±0.399 | 3.028 | 5.4 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | XAUUSD | H4 | 5Y | 48 | +26.6 | +0.555 ±0.385 | 2.93 | 5.4 | n<100 |
| supertrend_ema200_trend@v13 | -chop50 | XAUUSD | H4 | 10Y | 66 | +45.0 | +0.682 ±0.438 | 3.326 | 5.4 | n<100 |
| supertrend_ema200_trend@v13 | +chop618 | BTCUSD | H1 | 3Y | 151 | +37.6 | +0.249 ±0.233 | 1.628 | 5.6 |  |
| supertrend_ema200_trend@v13 | +chop618 | BTCUSD | H1 | 5Y | 218 | +49.5 | +0.227 ±0.184 | 1.589 | 6.9 |  |
| supertrend_ema200_trend@v13 | +chop618 | BTCUSD | H1 | 10Y | 324 | +73.0 | +0.225 ±0.181 | 1.507 | 18.2 | ! |
| supertrend_ema200_trend@v13 | +chop618 | BTCUSD | H4 | 3Y | 64 | +24.4 | +0.381 ±0.411 | 2.104 | 4.0 | n<100 |
| supertrend_ema200_trend@v13 | +chop618 | BTCUSD | H4 | 5Y | 101 | +21.4 | +0.212 ±0.281 | 1.558 | 8.5 |  |
| supertrend_ema200_trend@v13 | +chop618 | BTCUSD | H4 | 10Y | 150 | +47.2 | +0.315 ±0.287 | 1.761 | 8.5 | ! |
| supertrend_ema200_trend@v13 | +chop618 | XAUUSD | H1 | 3Y | 138 | +37.6 | +0.273 ±0.183 | 1.742 | 5.5 |  |
| supertrend_ema200_trend@v13 | +chop618 | XAUUSD | H1 | 5Y | 146 | +37.1 | +0.254 ±0.177 | 1.679 | 5.5 |  |
| supertrend_ema200_trend@v13 | +chop618 | XAUUSD | H1 | 10Y | 213 | +53.5 | +0.251 ±0.148 | 1.691 | 7.1 |  |
| supertrend_ema200_trend@v13 | +chop618 | XAUUSD | H4 | 3Y | 73 | +31.3 | +0.428 ±0.306 | 2.411 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +chop618 | XAUUSD | H4 | 5Y | 77 | +30.7 | +0.398 ±0.292 | 2.286 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +chop618 | XAUUSD | H4 | 10Y | 113 | +41.4 | +0.367 ±0.279 | 2.139 | 6.4 |  |
| supertrend_ema200_trend@v13 | -chop618 | BTCUSD | H1 | 3Y | 3 | -1.4 | -0.479 ±0.320 | 0.0 | 1.4 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | BTCUSD | H1 | 5Y | 4 | -2.5 | -0.618 ±0.322 | 0.0 | 2.5 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | BTCUSD | H1 | 10Y | 4 | -2.5 | -0.618 ±0.322 | 0.0 | 2.5 | n<100 ! |
| supertrend_ema200_trend@v13 | -chop618 | BTCUSD | H4 | 3Y | 2 | -1.2 | -0.594 ±0.694 | 0.0 | 1.2 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | BTCUSD | H4 | 5Y | 3 | -0.8 | -0.260 ±0.680 | 0.343 | 1.2 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | BTCUSD | H4 | 10Y | 3 | -0.8 | -0.260 ±0.680 | 0.343 | 1.2 | n<100 ! |
| supertrend_ema200_trend@v13 | -chop618 | XAUUSD | H1 | 3Y | 5 | -0.4 | -0.077 ±0.566 | 0.745 | 1.5 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | XAUUSD | H1 | 5Y | 6 | +1.8 | +0.293 ±0.763 | 2.168 | 1.5 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | XAUUSD | H1 | 10Y | 7 | +0.9 | +0.128 ±0.699 | 1.381 | 1.5 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | XAUUSD | H4 | 3Y | 1 | +1.4 | +1.379 | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | XAUUSD | H4 | 5Y | 1 | +1.4 | +1.379 | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -chop618 | XAUUSD | H4 | 10Y | 2 | +6.9 | +3.450 ±3.408 | - | 0.0 | n<100 |

Data warnings:
- supertrend_ema200_trend@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+er03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+er03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-er03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-er03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+er05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+er05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-er05|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-er05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+chop50|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+chop50|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-chop50|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-chop50|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+chop618|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+chop618|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-chop618|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-chop618|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
