# JOB auto-regime-supertrend_ema200_trend-v13 | filter | supertrend_ema200_trend@v13 | 2026-10-19 01:51 UTC | 72 runs in 382s
Q: Does supertrend_ema200_trend@v13 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | 5Y | 512 | +139.8 | +0.273 ±0.116 | +3.71 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v13 | +vol_calm | 5Y | 164 | +78.2 | +0.477 ±0.255 | +2.97 | screen ✓ |
| supertrend_ema200_trend@v13 | +vol_calm | 10Y | 263 | +123.0 | +0.468 ±0.232 | +3.21 | screen ✓ |
| supertrend_ema200_trend@v13 | -vol_calm | 5Y | 355 | +62.0 | +0.175 ±0.118 | +2.31 | screen ✓ |
| supertrend_ema200_trend@v13 | -vol_calm | 10Y | 559 | +97.9 | +0.175 ±0.108 | +2.53 | screen ✓ |
| supertrend_ema200_trend@v13 | +vol_expanding | 5Y | 141 | +40.3 | +0.286 ±0.202 | +2.25 | screen ✓ |
| supertrend_ema200_trend@v13 | +vol_expanding | 10Y | 225 | +48.0 | +0.213 ±0.158 | +2.07 | screen ✓ |
| supertrend_ema200_trend@v13 | -vol_expanding | 5Y | 376 | +102.0 | +0.271 ±0.139 | +3.11 | screen ✓ |
| supertrend_ema200_trend@v13 | -vol_expanding | 10Y | 595 | +174.9 | +0.294 ±0.132 | +3.46 | screen ✓ |
| supertrend_ema200_trend@v13 | +d1_uptrend | 5Y | 404 | +100.4 | +0.249 ±0.130 | +3.03 | screen ✓ |
| supertrend_ema200_trend@v13 | +d1_uptrend | 10Y | 634 | +169.5 | +0.267 ±0.111 | +3.65 | screen ✓ |
| supertrend_ema200_trend@v13 | -d1_uptrend | 5Y | 108 | +39.4 | +0.364 | +2.24 |  |
| supertrend_ema200_trend@v13 | -d1_uptrend | 10Y | 181 | +51.0 | +0.282 ±0.275 | +1.64 | screen ✓ |
| supertrend_ema200_trend@v13 | +d1_mom12_with | 5Y | 512 | +139.8 | +0.273 ±0.116 | +3.71 | screen ✓ |
| supertrend_ema200_trend@v13 | +d1_mom12_with | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v13 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| supertrend_ema200_trend@v13 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 5Y | 193 | +47.3 | +0.245 ±0.204 | 1.629 | 5.6 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v13 | +vol_calm | BTCUSD | H1 | 5Y | 77 | +31.4 | +0.408 ±0.418 | 1.953 | 7.0 | n<100 |
| supertrend_ema200_trend@v13 | +vol_calm | BTCUSD | H1 | 10Y | 123 | +39.7 | +0.323 ±0.334 | 1.667 | 10.3 | ! |
| supertrend_ema200_trend@v13 | +vol_calm | BTCUSD | H4 | 5Y | 31 | +12.2 | +0.394 ±0.650 | 1.945 | 4.6 | n<100 |
| supertrend_ema200_trend@v13 | +vol_calm | BTCUSD | H4 | 10Y | 54 | +30.2 | +0.559 ±0.645 | 2.199 | 4.6 | n<100 ! |
| supertrend_ema200_trend@v13 | +vol_calm | XAUUSD | H1 | 5Y | 41 | +29.5 | +0.720 ±0.415 | 3.157 | 2.4 | n<100 |
| supertrend_ema200_trend@v13 | +vol_calm | XAUUSD | H1 | 10Y | 57 | +31.6 | +0.554 ±0.333 | 2.662 | 2.4 | n<100 |
| supertrend_ema200_trend@v13 | +vol_calm | XAUUSD | H4 | 5Y | 15 | +5.0 | +0.336 ±0.411 | 2.344 | 2.0 | n<100 |
| supertrend_ema200_trend@v13 | +vol_calm | XAUUSD | H4 | 10Y | 29 | +21.5 | +0.741 ±0.768 | 3.705 | 2.1 | n<100 |
| supertrend_ema200_trend@v13 | -vol_calm | BTCUSD | H1 | 5Y | 120 | +17.3 | +0.145 ±0.192 | 1.394 | 4.4 |  |
| supertrend_ema200_trend@v13 | -vol_calm | BTCUSD | H1 | 10Y | 208 | +33.1 | +0.159 ±0.204 | 1.376 | 15.8 | ! |
| supertrend_ema200_trend@v13 | -vol_calm | BTCUSD | H4 | 5Y | 58 | +9.5 | +0.163 ±0.341 | 1.451 | 6.4 | n<100 |
| supertrend_ema200_trend@v13 | -vol_calm | BTCUSD | H4 | 10Y | 99 | +16.3 | +0.164 ±0.257 | 1.428 | 7.1 | n<100 ! |
| supertrend_ema200_trend@v13 | -vol_calm | XAUUSD | H1 | 5Y | 114 | +8.2 | +0.072 ±0.168 | 1.189 | 8.2 |  |
| supertrend_ema200_trend@v13 | -vol_calm | XAUUSD | H1 | 10Y | 166 | +21.7 | +0.131 ±0.152 | 1.35 | 12.0 |  |
| supertrend_ema200_trend@v13 | -vol_calm | XAUUSD | H4 | 5Y | 63 | +27.0 | +0.429 ±0.346 | 2.344 | 5.8 | n<100 |
| supertrend_ema200_trend@v13 | -vol_calm | XAUUSD | H4 | 10Y | 86 | +26.8 | +0.312 ±0.280 | 1.944 | 6.4 | n<100 |
| supertrend_ema200_trend@v13 | +vol_expanding | BTCUSD | H1 | 5Y | 49 | +14.8 | +0.301 ±0.283 | 2.03 | 3.3 | n<100 |
| supertrend_ema200_trend@v13 | +vol_expanding | BTCUSD | H1 | 10Y | 81 | +15.7 | +0.194 ±0.244 | 1.552 | 4.0 | n<100 ! |
| supertrend_ema200_trend@v13 | +vol_expanding | BTCUSD | H4 | 5Y | 25 | +2.9 | +0.114 ±0.685 | 1.242 | 5.6 | n<100 |
| supertrend_ema200_trend@v13 | +vol_expanding | BTCUSD | H4 | 10Y | 47 | +2.4 | +0.051 ±0.406 | 1.114 | 6.6 | n<100 ! |
| supertrend_ema200_trend@v13 | +vol_expanding | XAUUSD | H1 | 5Y | 48 | +6.4 | +0.134 ±0.252 | 1.406 | 6.7 | n<100 |
| supertrend_ema200_trend@v13 | +vol_expanding | XAUUSD | H1 | 10Y | 70 | +16.6 | +0.237 ±0.251 | 1.711 | 6.7 | n<100 |
| supertrend_ema200_trend@v13 | +vol_expanding | XAUUSD | H4 | 5Y | 19 | +16.2 | +0.854 ±0.712 | 4.916 | 1.4 | n<100 |
| supertrend_ema200_trend@v13 | +vol_expanding | XAUUSD | H4 | 10Y | 27 | +13.3 | +0.493 ±0.532 | 2.85 | 3.0 | n<100 |
| supertrend_ema200_trend@v13 | -vol_expanding | BTCUSD | H1 | 5Y | 147 | +32.6 | +0.222 ±0.252 | 1.52 | 7.0 |  |
| supertrend_ema200_trend@v13 | -vol_expanding | BTCUSD | H1 | 10Y | 249 | +55.6 | +0.223 ±0.223 | 1.468 | 20.1 | ! |
| supertrend_ema200_trend@v13 | -vol_expanding | BTCUSD | H4 | 5Y | 64 | +18.8 | +0.294 ±0.351 | 1.85 | 7.1 | n<100 |
| supertrend_ema200_trend@v13 | -vol_expanding | BTCUSD | H4 | 10Y | 106 | +44.1 | +0.416 ±0.364 | 2.041 | 7.1 | ! |
| supertrend_ema200_trend@v13 | -vol_expanding | XAUUSD | H1 | 5Y | 106 | +34.8 | +0.328 ±0.220 | 1.862 | 4.0 |  |
| supertrend_ema200_trend@v13 | -vol_expanding | XAUUSD | H1 | 10Y | 152 | +40.2 | +0.265 ±0.176 | 1.711 | 5.6 |  |
| supertrend_ema200_trend@v13 | -vol_expanding | XAUUSD | H4 | 5Y | 59 | +15.8 | +0.268 ±0.304 | 1.803 | 5.1 | n<100 |
| supertrend_ema200_trend@v13 | -vol_expanding | XAUUSD | H4 | 10Y | 88 | +35.0 | +0.398 ±0.336 | 2.201 | 6.8 | n<100 |
| supertrend_ema200_trend@v13 | +d1_uptrend | BTCUSD | H1 | 5Y | 126 | +29.3 | +0.232 ±0.283 | 1.553 | 10.8 |  |
| supertrend_ema200_trend@v13 | +d1_uptrend | BTCUSD | H1 | 10Y | 218 | +41.3 | +0.189 ±0.210 | 1.423 | 15.7 | ! |
| supertrend_ema200_trend@v13 | +d1_uptrend | BTCUSD | H4 | 5Y | 54 | +7.3 | +0.135 ±0.378 | 1.335 | 5.6 | n<100 |
| supertrend_ema200_trend@v13 | +d1_uptrend | BTCUSD | H4 | 10Y | 93 | +30.5 | +0.328 ±0.311 | 1.861 | 6.3 | n<100 ! |
| supertrend_ema200_trend@v13 | +d1_uptrend | XAUUSD | H1 | 5Y | 147 | +31.4 | +0.214 ±0.166 | 1.578 | 8.2 |  |
| supertrend_ema200_trend@v13 | +d1_uptrend | XAUUSD | H1 | 10Y | 210 | +48.8 | +0.232 ±0.144 | 1.644 | 8.2 |  |
| supertrend_ema200_trend@v13 | +d1_uptrend | XAUUSD | H4 | 5Y | 77 | +32.4 | +0.421 ±0.293 | 2.384 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +d1_uptrend | XAUUSD | H4 | 10Y | 113 | +48.9 | +0.433 ±0.289 | 2.366 | 5.3 |  |
| supertrend_ema200_trend@v13 | -d1_uptrend | BTCUSD | H1 | 5Y | 67 | +18.0 | +0.269 ±0.250 | 1.809 | 5.2 | n<100 |
| supertrend_ema200_trend@v13 | -d1_uptrend | BTCUSD | H1 | 10Y | 109 | +30.0 | +0.275 ±0.338 | 1.622 | 12.5 | ! |
| supertrend_ema200_trend@v13 | -d1_uptrend | BTCUSD | H4 | 5Y | 35 | +14.3 | +0.410 ±0.555 | 2.19 | 4.9 | n<100 |
| supertrend_ema200_trend@v13 | -d1_uptrend | BTCUSD | H4 | 10Y | 60 | +15.9 | +0.265 ±0.535 | 1.574 | 8.6 | n<100 ! |
| supertrend_ema200_trend@v13 | -d1_uptrend | XAUUSD | H1 | 5Y | 5 | +7.4 | +1.485 ±1.830 | 5.217 | 1.8 | n<100 |
| supertrend_ema200_trend@v13 | -d1_uptrend | XAUUSD | H1 | 10Y | 10 | +5.7 | +0.565 ±1.023 | 2.349 | 3.5 | n<100 |
| supertrend_ema200_trend@v13 | -d1_uptrend | XAUUSD | H4 | 5Y | 1 | -0.4 | -0.404 | 0.0 | 0.4 | n<100 |
| supertrend_ema200_trend@v13 | -d1_uptrend | XAUUSD | H4 | 10Y | 2 | -0.6 | -0.284 ±0.197 | 0.0 | 0.6 | n<100 |
| supertrend_ema200_trend@v13 | +d1_mom12_with | BTCUSD | H1 | 5Y | 193 | +47.3 | +0.245 ±0.204 | 1.629 | 5.6 |  |
| supertrend_ema200_trend@v13 | +d1_mom12_with | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v13 | +d1_mom12_with | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v13 | +d1_mom12_with | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v13 | +d1_mom12_with | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | +d1_mom12_with | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v13 | +d1_mom12_with | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +d1_mom12_with | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v13 | -d1_mom12_with | BTCUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -d1_mom12_with | BTCUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| supertrend_ema200_trend@v13 | -d1_mom12_with | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -d1_mom12_with | BTCUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| supertrend_ema200_trend@v13 | -d1_mom12_with | XAUUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -d1_mom12_with | XAUUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |

Data warnings:
- supertrend_ema200_trend@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
