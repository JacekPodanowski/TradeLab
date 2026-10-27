# JOB er-strength-supertrend | filter | supertrend_ema200_trend@v15 | 2026-10-27 08:33 UTC | 60 runs in 424s
Q: Does a stricter or slower efficiency gate lift supertrend_ema200_trend v15?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | base | 3Y | 231 | +118.4 | +0.513 ±0.194 | +4.14 | screen ✓ |
| supertrend_ema200_trend@v15 | base | 5Y | 297 | +126.2 | +0.425 ±0.165 | +4.09 | screen ✓ |
| supertrend_ema200_trend@v15 | base | 10Y | 440 | +199.3 | +0.453 ±0.162 | +4.32 | screen ✓ |
| supertrend_ema200_trend@v15 | +er04 | 3Y | 158 | +106.5 | +0.674 ±0.262 | +3.85 | screen ✓ |
| supertrend_ema200_trend@v15 | +er04 | 5Y | 206 | +117.8 | +0.572 ±0.220 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v15 | +er04 | 10Y | 307 | +167.1 | +0.544 ±0.211 | +3.96 | screen ✓ |
| supertrend_ema200_trend@v15 | -er04 | 3Y | 75 | +16.9 | +0.225 ±0.249 | +1.42 | n<100 screen ✓ |
| supertrend_ema200_trend@v15 | -er04 | 5Y | 93 | +13.3 | +0.143 ±0.208 | +1.09 | n<100 screen ✓ |
| supertrend_ema200_trend@v15 | -er04 | 10Y | 135 | +37.1 | +0.275 ±0.232 | +1.91 | screen ✓ |
| supertrend_ema200_trend@v15 | +erl03 | 3Y | 39 | +20.4 | +0.523 | +1.37 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | 5Y | 47 | +21.2 | +0.451 | +1.40 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | 10Y | 71 | +19.5 | +0.275 ±0.356 | +1.22 | n<100 screen ✓ |
| supertrend_ema200_trend@v15 | -erl03 | 3Y | 194 | +103.0 | +0.531 ±0.204 | +4.06 | screen ✓ |
| supertrend_ema200_trend@v15 | -erl03 | 5Y | 253 | +109.3 | +0.432 ±0.173 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v15 | -erl03 | 10Y | 372 | +184.0 | +0.495 ±0.181 | +4.30 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 3Y | 84 | +33.2 | +0.395 ±0.360 | 2.006 | 8.6 | n<100 |
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 5Y | 125 | +43.0 | +0.344 ±0.275 | 1.932 | 8.6 |  |
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 10Y | 178 | +66.4 | +0.373 ±0.275 | 1.876 | 14.6 | ! |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 3Y | 32 | +27.7 | +0.864 ±0.638 | 4.507 | 2.0 | n<100 |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 5Y | 53 | +28.9 | +0.545 ±0.428 | 2.773 | 4.6 | n<100 |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 10Y | 87 | +56.9 | +0.654 ±0.432 | 2.844 | 4.8 | n<100 ! |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 3Y | 72 | +40.4 | +0.562 ±0.280 | 2.791 | 3.1 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 5Y | 75 | +37.7 | +0.502 ±0.275 | 2.486 | 3.8 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 10Y | 110 | +46.2 | +0.420 ±0.222 | 2.249 | 5.1 |  |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 3Y | 43 | +17.2 | +0.399 ±0.390 | 2.335 | 3.4 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 5Y | 44 | +16.7 | +0.379 ±0.382 | 2.253 | 3.9 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 10Y | 65 | +29.8 | +0.459 ±0.413 | 2.498 | 6.0 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | BTCUSD | H1 | 3Y | 60 | +34.2 | +0.571 ±0.482 | 2.491 | 6.0 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | BTCUSD | H1 | 5Y | 89 | +46.9 | +0.527 ±0.369 | 2.503 | 6.0 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | BTCUSD | H1 | 10Y | 127 | +46.2 | +0.364 ±0.331 | 1.82 | 17.5 | ! |
| supertrend_ema200_trend@v15 | +er04 | BTCUSD | H4 | 3Y | 23 | +20.7 | +0.900 ±0.865 | 4.084 | 2.5 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | BTCUSD | H4 | 5Y | 39 | +21.6 | +0.554 ±0.563 | 2.574 | 5.2 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | BTCUSD | H4 | 10Y | 61 | +51.5 | +0.844 ±0.597 | 3.233 | 5.2 | n<100 ! |
| supertrend_ema200_trend@v15 | +er04 | XAUUSD | H1 | 3Y | 48 | +40.8 | +0.849 ±0.389 | 4.331 | 1.7 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | XAUUSD | H1 | 5Y | 50 | +39.0 | +0.780 ±0.382 | 3.788 | 2.8 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | XAUUSD | H1 | 10Y | 75 | +45.9 | +0.612 ±0.307 | 2.95 | 4.1 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | XAUUSD | H4 | 3Y | 27 | +10.8 | +0.401 ±0.451 | 2.317 | 2.7 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | XAUUSD | H4 | 5Y | 28 | +10.3 | +0.370 ±0.438 | 2.191 | 3.2 | n<100 |
| supertrend_ema200_trend@v15 | +er04 | XAUUSD | H4 | 10Y | 44 | +23.5 | +0.535 ±0.550 | 2.647 | 5.6 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | BTCUSD | H1 | 3Y | 24 | -1.1 | -0.045 ±0.341 | 0.891 | 5.7 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | BTCUSD | H1 | 5Y | 36 | -3.9 | -0.109 ±0.246 | 0.737 | 6.8 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | BTCUSD | H1 | 10Y | 51 | +20.2 | +0.396 ±0.498 | 2.037 | 6.8 | n<100 ! |
| supertrend_ema200_trend@v15 | -er04 | BTCUSD | H4 | 3Y | 9 | +7.0 | +0.774 ±0.594 | 6.924 | 1.2 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | BTCUSD | H4 | 5Y | 14 | +7.3 | +0.520 ±0.439 | 3.838 | 1.2 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | BTCUSD | H4 | 10Y | 26 | +5.4 | +0.208 ±0.340 | 1.695 | 4.4 | n<100 ! |
| supertrend_ema200_trend@v15 | -er04 | XAUUSD | H1 | 3Y | 26 | +4.6 | +0.178 ±0.412 | 1.424 | 3.8 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | XAUUSD | H1 | 5Y | 27 | +3.6 | +0.134 ±0.403 | 1.303 | 3.8 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | XAUUSD | H1 | 10Y | 37 | +5.3 | +0.142 ±0.308 | 1.374 | 3.8 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | XAUUSD | H4 | 3Y | 16 | +6.3 | +0.397 ±0.741 | 2.367 | 2.9 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | XAUUSD | H4 | 5Y | 16 | +6.3 | +0.397 ±0.741 | 2.367 | 2.9 | n<100 |
| supertrend_ema200_trend@v15 | -er04 | XAUUSD | H4 | 10Y | 21 | +6.3 | +0.300 ±0.570 | 2.118 | 2.9 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | BTCUSD | H1 | 3Y | 22 | +14.9 | +0.677 ±0.930 | 2.966 | 4.0 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | BTCUSD | H1 | 5Y | 29 | +16.7 | +0.576 ±0.719 | 2.833 | 4.0 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | BTCUSD | H1 | 10Y | 41 | +12.0 | +0.292 ±0.532 | 1.726 | 5.9 | n<100 ! |
| supertrend_ema200_trend@v15 | +erl03 | BTCUSD | H4 | 3Y | 1 | -1.0 | -1.014 | 0.0 | 1.0 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | BTCUSD | H4 | 5Y | 1 | -1.0 | -1.014 | 0.0 | 1.0 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | BTCUSD | H4 | 10Y | 6 | -1.9 | -0.316 ±0.775 | 0.511 | 2.7 | n<100 ! |
| supertrend_ema200_trend@v15 | +erl03 | XAUUSD | H1 | 3Y | 13 | +7.5 | +0.576 ±0.820 | 2.72 | 3.3 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | XAUUSD | H1 | 5Y | 14 | +6.5 | +0.462 ±0.782 | 2.207 | 4.3 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | XAUUSD | H1 | 10Y | 19 | +10.3 | +0.543 ±0.623 | 2.823 | 4.4 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | XAUUSD | H4 | 3Y | 3 | -1.0 | -0.326 ±0.483 | 0.211 | 1.0 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | XAUUSD | H4 | 5Y | 3 | -1.0 | -0.326 ±0.483 | 0.211 | 1.0 | n<100 |
| supertrend_ema200_trend@v15 | +erl03 | XAUUSD | H4 | 10Y | 5 | -0.9 | -0.170 ±0.312 | 0.331 | 1.0 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | BTCUSD | H1 | 3Y | 62 | +18.3 | +0.294 ±0.363 | 1.719 | 5.9 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | BTCUSD | H1 | 5Y | 96 | +26.3 | +0.273 ±0.286 | 1.71 | 6.9 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | BTCUSD | H1 | 10Y | 137 | +54.4 | +0.397 ±0.321 | 1.917 | 12.0 | ! |
| supertrend_ema200_trend@v15 | -erl03 | BTCUSD | H4 | 3Y | 31 | +28.7 | +0.925 ±0.651 | 5.172 | 2.0 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | BTCUSD | H4 | 5Y | 52 | +29.9 | +0.575 ±0.434 | 2.957 | 4.6 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | BTCUSD | H4 | 10Y | 81 | +58.8 | +0.726 ±0.459 | 3.179 | 4.6 | n<100 ! |
| supertrend_ema200_trend@v15 | -erl03 | XAUUSD | H1 | 3Y | 61 | +37.9 | +0.622 ±0.317 | 3.014 | 3.6 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | XAUUSD | H1 | 5Y | 64 | +35.5 | +0.555 ±0.308 | 2.673 | 3.6 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | XAUUSD | H1 | 10Y | 94 | +40.2 | +0.427 ±0.248 | 2.234 | 5.0 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | XAUUSD | H4 | 3Y | 40 | +18.1 | +0.454 ±0.415 | 2.562 | 3.4 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | XAUUSD | H4 | 5Y | 41 | +17.7 | +0.431 ±0.406 | 2.462 | 3.9 | n<100 |
| supertrend_ema200_trend@v15 | -erl03 | XAUUSD | H4 | 10Y | 60 | +30.7 | +0.511 ±0.446 | 2.646 | 6.0 | n<100 |

Data warnings:
- supertrend_ema200_trend@v15|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|+er04|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|+er04|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|-er04|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|-er04|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|+erl03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|+erl03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|-erl03|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|-erl03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
