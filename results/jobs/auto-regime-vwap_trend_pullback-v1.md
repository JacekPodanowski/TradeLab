# JOB auto-regime-vwap_trend_pullback-v1 | filter | vwap_trend_pullback@v1 | 2026-10-15 13:25 UTC | 28 runs in 199s
Q: Does vwap_trend_pullback@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | base | 5Y | 785 | +151.9 | +0.194 ±0.130 | screen ✓ |
| vwap_trend_pullback@v1 | base | 10Y | 1282 | +93.0 | +0.073 ±0.105 | screen ✓ |
| vwap_trend_pullback@v1 | +vol_calm | 5Y | 463 | +104.1 | +0.225 ±0.198 | screen ✓ |
| vwap_trend_pullback@v1 | +vol_calm | 10Y | 761 | +72.6 | +0.095 ±0.159 | screen ✓ |
| vwap_trend_pullback@v1 | -vol_calm | 5Y | 541 | +116.1 | +0.215 ±0.150 | screen ✓ |
| vwap_trend_pullback@v1 | -vol_calm | 10Y | 891 | +68.4 | +0.077 ±0.122 | screen ✓ |
| vwap_trend_pullback@v1 | +vol_expanding | 5Y | 284 | +31.3 | +0.110 ±0.198 | screen ✓ |
| vwap_trend_pullback@v1 | +vol_expanding | 10Y | 483 | +34.1 | +0.071 ±0.168 |  |
| vwap_trend_pullback@v1 | -vol_expanding | 5Y | 701 | +147.6 | +0.211 ±0.142 | screen ✓ |
| vwap_trend_pullback@v1 | -vol_expanding | 10Y | 1116 | +104.8 | +0.094 ±0.119 | screen ✓ |
| vwap_trend_pullback@v1 | +d1_uptrend | 5Y | 395 | +72.6 | +0.184 ±0.164 | screen ✓ |
| vwap_trend_pullback@v1 | +d1_uptrend | 10Y | 721 | +84.5 | +0.117 ±0.133 | screen ✓ |
| vwap_trend_pullback@v1 | -d1_uptrend | 5Y | 359 | +74.1 | +0.206 ±0.227 | screen ✓ |
| vwap_trend_pullback@v1 | -d1_uptrend | 10Y | 556 | +26.8 | +0.048 ±0.181 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | base | BTCUSD | H4 | 5Y | 381 | +73.3 | +0.193 ±0.200 | 1.467 | 16.6 |  |
| vwap_trend_pullback@v1 | base | BTCUSD | H4 | 10Y | 635 | +69.1 | +0.109 ±0.160 | 1.215 | 36.9 | ! |
| vwap_trend_pullback@v1 | base | ETHUSD | H4 | 5Y | 404 | +78.6 | +0.195 ±0.169 | 1.504 | 11.8 |  |
| vwap_trend_pullback@v1 | base | ETHUSD | H4 | 10Y | 647 | +23.9 | +0.037 ±0.137 | 1.072 | 79.4 | ! |
| vwap_trend_pullback@v1 | +vol_calm | BTCUSD | H4 | 5Y | 215 | +58.2 | +0.271 ±0.310 | 1.55 | 16.3 |  |
| vwap_trend_pullback@v1 | +vol_calm | BTCUSD | H4 | 10Y | 381 | +68.7 | +0.180 ±0.242 | 1.3 | 39.8 | ! |
| vwap_trend_pullback@v1 | +vol_calm | ETHUSD | H4 | 5Y | 248 | +45.9 | +0.185 ±0.254 | 1.378 | 13.6 |  |
| vwap_trend_pullback@v1 | +vol_calm | ETHUSD | H4 | 10Y | 380 | +4.0 | +0.010 ±0.208 | 1.017 | 69.2 | ! |
| vwap_trend_pullback@v1 | -vol_calm | BTCUSD | H4 | 5Y | 272 | +69.0 | +0.254 ±0.226 | 1.625 | 15.6 |  |
| vwap_trend_pullback@v1 | -vol_calm | BTCUSD | H4 | 10Y | 437 | +81.3 | +0.186 ±0.194 | 1.367 | 16.8 | ! |
| vwap_trend_pullback@v1 | -vol_calm | ETHUSD | H4 | 5Y | 269 | +47.1 | +0.175 ±0.197 | 1.43 | 10.8 |  |
| vwap_trend_pullback@v1 | -vol_calm | ETHUSD | H4 | 10Y | 454 | -12.9 | -0.028 ±0.148 | 0.948 | 68.1 | ! |
| vwap_trend_pullback@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 134 | +29.0 | +0.217 ±0.323 | 1.453 | 12.4 |  |
| vwap_trend_pullback@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 236 | +42.6 | +0.181 ±0.269 | 1.321 | 18.7 | ! |
| vwap_trend_pullback@v1 | +vol_expanding | ETHUSD | H4 | 5Y | 150 | +2.2 | +0.015 ±0.240 | 1.028 | 12.3 |  |
| vwap_trend_pullback@v1 | +vol_expanding | ETHUSD | H4 | 10Y | 247 | -8.6 | -0.035 ±0.204 | 0.944 | 27.4 | ! |
| vwap_trend_pullback@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 341 | +75.6 | +0.222 ±0.217 | 1.519 | 14.9 |  |
| vwap_trend_pullback@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 553 | +82.6 | +0.149 ±0.185 | 1.279 | 36.8 | ! |
| vwap_trend_pullback@v1 | -vol_expanding | ETHUSD | H4 | 5Y | 360 | +72.0 | +0.200 ±0.185 | 1.499 | 12.7 |  |
| vwap_trend_pullback@v1 | -vol_expanding | ETHUSD | H4 | 10Y | 563 | +22.2 | +0.039 ±0.151 | 1.074 | 74.5 | ! |
| vwap_trend_pullback@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 195 | +47.0 | +0.241 ±0.248 | 1.648 | 12.9 |  |
| vwap_trend_pullback@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 360 | +67.0 | +0.186 ±0.200 | 1.411 | 14.5 | ! |
| vwap_trend_pullback@v1 | +d1_uptrend | ETHUSD | H4 | 5Y | 200 | +25.6 | +0.128 ±0.215 | 1.327 | 11.8 |  |
| vwap_trend_pullback@v1 | +d1_uptrend | ETHUSD | H4 | 10Y | 361 | +17.5 | +0.049 ±0.175 | 1.099 | 37.6 | ! |
| vwap_trend_pullback@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 174 | +19.7 | +0.113 ±0.344 | 1.225 | 12.8 |  |
| vwap_trend_pullback@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 284 | +10.7 | +0.038 ±0.270 | 1.061 | 37.2 | ! |
| vwap_trend_pullback@v1 | -d1_uptrend | ETHUSD | H4 | 5Y | 185 | +54.4 | +0.294 ±0.300 | 1.685 | 11.0 |  |
| vwap_trend_pullback@v1 | -d1_uptrend | ETHUSD | H4 | 10Y | 272 | +16.1 | +0.059 ±0.239 | 1.102 | 47.7 | ! |

Data warnings:
- vwap_trend_pullback@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
