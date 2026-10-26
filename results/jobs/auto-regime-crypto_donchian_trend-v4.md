# JOB auto-regime-crypto_donchian_trend-v4 | filter | crypto_donchian_trend@v4 | 2026-10-26 19:45 UTC | 36 runs in 293s
Q: Does crypto_donchian_trend@v4 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | base | 5Y | 100 | +36.0 | +0.360 ±0.382 | +1.52 | screen ✓ |
| crypto_donchian_trend@v4 | base | 10Y | 163 | +55.0 | +0.338 ±0.315 | +1.70 | screen ✓ |
| crypto_donchian_trend@v4 | +vol_calm | 5Y | 35 | +31.1 | +0.890 ±0.916 | +1.57 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | +vol_calm | 10Y | 66 | +18.9 | +0.286 ±0.564 | +0.83 | n<100 |
| crypto_donchian_trend@v4 | -vol_calm | 5Y | 88 | +14.2 | +0.161 ±0.314 | +0.83 | n<100 |
| crypto_donchian_trend@v4 | -vol_calm | 10Y | 136 | +41.1 | +0.302 ±0.320 | +1.52 | screen ✓ |
| crypto_donchian_trend@v4 | +vol_expanding | 5Y | 56 | +17.1 | +0.305 ±0.386 | +1.31 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | +vol_expanding | 10Y | 91 | +30.7 | +0.337 ±0.359 | +1.56 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -vol_expanding | 5Y | 84 | +22.3 | +0.266 ±0.436 | +0.99 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -vol_expanding | 10Y | 133 | +30.1 | +0.226 ±0.345 | +1.06 | screen ✓ |
| crypto_donchian_trend@v4 | +d1_uptrend | 5Y | 53 | +15.4 | +0.291 ±0.577 | +0.83 | n<100 |
| crypto_donchian_trend@v4 | +d1_uptrend | 10Y | 93 | +40.2 | +0.432 ±0.432 | +1.59 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -d1_uptrend | 5Y | 47 | +9.5 | +0.203 ±0.479 | +0.69 | n<100 |
| crypto_donchian_trend@v4 | -d1_uptrend | 10Y | 74 | -10.7 | -0.145 ±0.359 | -0.64 | n<100 |
| crypto_donchian_trend@v4 | +d1_mom12_with | 5Y | 65 | +17.2 | +0.265 ±0.467 | +0.93 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | +d1_mom12_with | 10Y | 111 | +29.5 | +0.266 ±0.363 | +1.16 | screen ✓ |
| crypto_donchian_trend@v4 | -d1_mom12_with | 5Y | 33 | +14.0 | +0.425 ±0.678 | +1.02 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -d1_mom12_with | 10Y | 55 | +4.9 | +0.089 ±0.492 | +0.30 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 5Y | 52 | +12.2 | +0.234 ±0.552 | 1.369 | 7.4 | n<100 |
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 10Y | 84 | +35.4 | +0.422 ±0.496 | 1.618 | 13.0 | n<100 ! |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 5Y | 48 | +23.9 | +0.497 ±0.530 | 2.009 | 7.0 | n<100 |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 10Y | 79 | +19.6 | +0.248 ±0.384 | 1.426 | 17.0 | n<100 ! |
| crypto_donchian_trend@v4 | +vol_calm | BTCUSD | H4 | 5Y | 20 | +14.8 | +0.742 ±1.273 | 2.112 | 6.3 | n<100 |
| crypto_donchian_trend@v4 | +vol_calm | BTCUSD | H4 | 10Y | 36 | +14.8 | +0.410 ±0.829 | 1.528 | 10.3 | n<100 ! |
| crypto_donchian_trend@v4 | +vol_calm | ETHUSD | H4 | 5Y | 15 | +16.3 | +1.087 ±1.347 | 3.058 | 1.8 | n<100 |
| crypto_donchian_trend@v4 | +vol_calm | ETHUSD | H4 | 10Y | 30 | +4.1 | +0.138 ±0.755 | 1.181 | 14.9 | n<100 ! |
| crypto_donchian_trend@v4 | -vol_calm | BTCUSD | H4 | 5Y | 44 | +5.0 | +0.113 ±0.476 | 1.19 | 8.5 | n<100 |
| crypto_donchian_trend@v4 | -vol_calm | BTCUSD | H4 | 10Y | 68 | +32.1 | +0.472 ±0.540 | 1.746 | 8.0 | n<100 ! |
| crypto_donchian_trend@v4 | -vol_calm | ETHUSD | H4 | 5Y | 44 | +9.2 | +0.209 ±0.415 | 1.406 | 7.3 | n<100 |
| crypto_donchian_trend@v4 | -vol_calm | ETHUSD | H4 | 10Y | 68 | +9.0 | +0.133 ±0.345 | 1.237 | 10.1 | n<100 ! |
| crypto_donchian_trend@v4 | +vol_expanding | BTCUSD | H4 | 5Y | 26 | +8.8 | +0.338 ±0.611 | 1.815 | 4.1 | n<100 |
| crypto_donchian_trend@v4 | +vol_expanding | BTCUSD | H4 | 10Y | 44 | +17.3 | +0.392 ±0.593 | 1.723 | 9.0 | n<100 ! |
| crypto_donchian_trend@v4 | +vol_expanding | ETHUSD | H4 | 5Y | 30 | +8.3 | +0.275 ±0.499 | 1.627 | 7.3 | n<100 |
| crypto_donchian_trend@v4 | +vol_expanding | ETHUSD | H4 | 10Y | 47 | +13.5 | +0.286 ±0.423 | 1.622 | 7.3 | n<100 ! |
| crypto_donchian_trend@v4 | -vol_expanding | BTCUSD | H4 | 5Y | 41 | +4.0 | +0.096 ±0.664 | 1.131 | 7.6 | n<100 |
| crypto_donchian_trend@v4 | -vol_expanding | BTCUSD | H4 | 10Y | 66 | +26.6 | +0.404 ±0.563 | 1.562 | 10.4 | n<100 ! |
| crypto_donchian_trend@v4 | -vol_expanding | ETHUSD | H4 | 5Y | 43 | +18.4 | +0.427 ±0.574 | 1.808 | 6.8 | n<100 |
| crypto_donchian_trend@v4 | -vol_expanding | ETHUSD | H4 | 10Y | 67 | +3.5 | +0.052 ±0.403 | 1.08 | 18.7 | n<100 ! |
| crypto_donchian_trend@v4 | +d1_uptrend | BTCUSD | H4 | 5Y | 31 | +9.2 | +0.296 ±0.785 | 1.467 | 7.3 | n<100 |
| crypto_donchian_trend@v4 | +d1_uptrend | BTCUSD | H4 | 10Y | 50 | +25.3 | +0.507 ±0.650 | 1.803 | 9.5 | n<100 ! |
| crypto_donchian_trend@v4 | +d1_uptrend | ETHUSD | H4 | 5Y | 22 | +6.2 | +0.283 ±0.864 | 1.487 | 7.3 | n<100 |
| crypto_donchian_trend@v4 | +d1_uptrend | ETHUSD | H4 | 10Y | 43 | +14.9 | +0.346 ±0.557 | 1.629 | 7.3 | n<100 ! |
| crypto_donchian_trend@v4 | -d1_uptrend | BTCUSD | H4 | 5Y | 19 | -1.0 | -0.053 ±0.783 | 0.923 | 6.3 | n<100 |
| crypto_donchian_trend@v4 | -d1_uptrend | BTCUSD | H4 | 10Y | 33 | -7.0 | -0.212 ±0.556 | 0.74 | 12.3 | n<100 ! |
| crypto_donchian_trend@v4 | -d1_uptrend | ETHUSD | H4 | 5Y | 28 | +10.5 | +0.377 ±0.609 | 1.77 | 4.0 | n<100 |
| crypto_donchian_trend@v4 | -d1_uptrend | ETHUSD | H4 | 10Y | 41 | -3.7 | -0.090 ±0.475 | 0.875 | 14.6 | n<100 ! |
| crypto_donchian_trend@v4 | +d1_mom12_with | BTCUSD | H4 | 5Y | 31 | +15.8 | +0.511 ±0.788 | 1.951 | 3.9 | n<100 |
| crypto_donchian_trend@v4 | +d1_mom12_with | BTCUSD | H4 | 10Y | 53 | +26.3 | +0.496 ±0.604 | 1.811 | 9.6 | n<100 ! |
| crypto_donchian_trend@v4 | +d1_mom12_with | ETHUSD | H4 | 5Y | 34 | +1.4 | +0.041 ±0.536 | 1.082 | 6.5 | n<100 |
| crypto_donchian_trend@v4 | +d1_mom12_with | ETHUSD | H4 | 10Y | 58 | +3.2 | +0.055 ±0.422 | 1.09 | 12.8 | n<100 ! |
| crypto_donchian_trend@v4 | -d1_mom12_with | BTCUSD | H4 | 5Y | 17 | -5.5 | -0.324 ±0.814 | 0.605 | 7.6 | n<100 |
| crypto_donchian_trend@v4 | -d1_mom12_with | BTCUSD | H4 | 10Y | 26 | -4.0 | -0.154 ±0.730 | 0.818 | 7.6 | n<100 ! |
| crypto_donchian_trend@v4 | -d1_mom12_with | ETHUSD | H4 | 5Y | 16 | +19.5 | +1.222 ±1.025 | 3.832 | 2.7 | n<100 |
| crypto_donchian_trend@v4 | -d1_mom12_with | ETHUSD | H4 | 10Y | 29 | +8.9 | +0.306 ±0.669 | 1.458 | 10.7 | n<100 ! |

Data warnings:
- crypto_donchian_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
