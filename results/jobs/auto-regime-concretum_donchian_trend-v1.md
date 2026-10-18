# JOB auto-regime-concretum_donchian_trend-v1 | filter | concretum_donchian_trend@v1 | 2026-10-18 22:31 UTC | 36 runs in 803s
Q: Does concretum_donchian_trend@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | base | 5Y | 29 | +5.8 | +0.202 ±0.716 | +0.47 | n<100 |
| concretum_donchian_trend@v1 | base | 10Y | 41 | +115.1 | +2.808 ±3.035 | +1.50 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | +vol_calm | 5Y | 9 | -6.6 | -0.731 ±0.422 | -2.13 | n<100 |
| concretum_donchian_trend@v1 | +vol_calm | 10Y | 15 | +2.9 | +0.192 ±1.790 | +0.18 | n<100 |
| concretum_donchian_trend@v1 | -vol_calm | 5Y | 24 | +8.9 | +0.370 ±0.850 | +0.72 | n<100 |
| concretum_donchian_trend@v1 | -vol_calm | 10Y | 40 | +102.7 | +2.568 ±3.071 | +1.36 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | +vol_expanding | 5Y | 22 | +10.2 | +0.462 ±0.923 | +0.83 | n<100 |
| concretum_donchian_trend@v1 | +vol_expanding | 10Y | 39 | +89.1 | +2.284 ±2.893 | +1.29 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | -vol_expanding | 5Y | 25 | -15.1 | -0.603 ±0.368 | -2.34 | n<100 |
| concretum_donchian_trend@v1 | -vol_expanding | 10Y | 36 | +72.7 | +2.020 ±2.795 | +1.18 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | +d1_uptrend | 5Y | 18 | +15.6 | +0.864 ±1.076 | +1.29 | n<100 |
| concretum_donchian_trend@v1 | +d1_uptrend | 10Y | 35 | +100.5 | +2.872 ±3.479 | +1.34 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | -d1_uptrend | 5Y | 5 | -1.7 | -0.337 ±0.955 | -0.62 | n<100 |
| concretum_donchian_trend@v1 | -d1_uptrend | 10Y | 9 | +8.2 | +0.917 ±3.035 | +0.52 | n<100 |
| concretum_donchian_trend@v1 | +d1_mom12_with | 5Y | 18 | +15.5 | +0.861 ±1.070 | +1.30 | n<100 |
| concretum_donchian_trend@v1 | +d1_mom12_with | 10Y | 33 | +100.3 | +3.040 ±3.678 | +1.34 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | -d1_mom12_with | 5Y | 7 | -4.5 | -0.640 ±0.801 | -1.25 | n<100 |
| concretum_donchian_trend@v1 | -d1_mom12_with | 10Y | 13 | +2.5 | +0.193 ±2.131 | +0.16 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | base | BTCUSD | H4 | 5Y | 13 | +5.0 | +0.383 ±1.236 | 1.515 | 6.4 | n<100 |
| concretum_donchian_trend@v1 | base | BTCUSD | H4 | 10Y | 20 | +70.0 | +3.499 ±4.370 | 4.813 | 8.2 | n<100 ! |
| concretum_donchian_trend@v1 | base | ETHUSD | H4 | 5Y | 16 | +0.9 | +0.055 ±0.857 | 1.076 | 9.8 | n<100 |
| concretum_donchian_trend@v1 | base | ETHUSD | H4 | 10Y | 21 | +45.2 | +2.150 ±4.309 | 3.155 | 12.7 | n<100 ! |
| concretum_donchian_trend@v1 | +vol_calm | BTCUSD | H4 | 5Y | 7 | -4.2 | -0.603 ±0.519 | 0.217 | 5.1 | n<100 |
| concretum_donchian_trend@v1 | +vol_calm | BTCUSD | H4 | 10Y | 11 | +7.5 | +0.678 ±2.423 | 1.832 | 7.2 | n<100 ! |
| concretum_donchian_trend@v1 | +vol_calm | ETHUSD | H4 | 5Y | 2 | -2.4 | -1.179 ±0.278 | 0.0 | 2.4 | n<100 |
| concretum_donchian_trend@v1 | +vol_calm | ETHUSD | H4 | 10Y | 4 | -4.6 | -1.145 ±0.128 | 0.0 | 4.6 | n<100 ! |
| concretum_donchian_trend@v1 | -vol_calm | BTCUSD | H4 | 5Y | 11 | +4.8 | +0.437 ±1.461 | 1.538 | 4.6 | n<100 |
| concretum_donchian_trend@v1 | -vol_calm | BTCUSD | H4 | 10Y | 19 | +57.5 | +3.029 ±4.489 | 3.937 | 9.1 | n<100 ! |
| concretum_donchian_trend@v1 | -vol_calm | ETHUSD | H4 | 5Y | 13 | +4.1 | +0.314 ±1.024 | 1.493 | 6.6 | n<100 |
| concretum_donchian_trend@v1 | -vol_calm | ETHUSD | H4 | 10Y | 21 | +45.2 | +2.150 ±4.309 | 3.155 | 12.7 | n<100 ! |
| concretum_donchian_trend@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 11 | +3.3 | +0.302 ±1.490 | 1.319 | 5.9 | n<100 |
| concretum_donchian_trend@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 20 | +49.0 | +2.449 ±4.252 | 3.235 | 7.2 | n<100 ! |
| concretum_donchian_trend@v1 | +vol_expanding | ETHUSD | H4 | 5Y | 11 | +6.8 | +0.622 ±1.161 | 2.24 | 3.9 | n<100 |
| concretum_donchian_trend@v1 | +vol_expanding | ETHUSD | H4 | 10Y | 19 | +40.1 | +2.111 ±4.021 | 3.296 | 11.9 | n<100 ! |
| concretum_donchian_trend@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 12 | -3.9 | -0.325 ±0.681 | 0.555 | 4.5 | n<100 |
| concretum_donchian_trend@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 18 | +37.4 | +2.079 ±2.638 | 3.678 | 4.5 | n<100 ! |
| concretum_donchian_trend@v1 | -vol_expanding | ETHUSD | H4 | 5Y | 13 | -11.2 | -0.859 ±0.311 | 0.097 | 11.5 | n<100 |
| concretum_donchian_trend@v1 | -vol_expanding | ETHUSD | H4 | 10Y | 18 | +35.3 | +1.960 ±5.022 | 2.793 | 11.5 | n<100 ! |
| concretum_donchian_trend@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 8 | +9.2 | +1.150 ±1.906 | 2.692 | 3.3 | n<100 |
| concretum_donchian_trend@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 16 | +53.5 | +3.344 ±5.263 | 4.542 | 8.2 | n<100 ! |
| concretum_donchian_trend@v1 | +d1_uptrend | ETHUSD | H4 | 5Y | 10 | +6.3 | +0.635 ±1.280 | 2.101 | 3.6 | n<100 |
| concretum_donchian_trend@v1 | +d1_uptrend | ETHUSD | H4 | 10Y | 19 | +47.0 | +2.475 ±4.756 | 3.494 | 10.1 | n<100 ! |
| concretum_donchian_trend@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 2 | -2.1 | -1.045 ±0.013 | 0.0 | 2.1 | n<100 |
| concretum_donchian_trend@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 4 | +12.2 | +3.041 ±6.696 | 4.937 | 3.1 | n<100 ! |
| concretum_donchian_trend@v1 | -d1_uptrend | ETHUSD | H4 | 5Y | 3 | +0.4 | +0.135 ±1.513 | 1.262 | 1.0 | n<100 |
| concretum_donchian_trend@v1 | -d1_uptrend | ETHUSD | H4 | 10Y | 5 | -3.9 | -0.783 ±1.363 | 0.333 | 5.3 | n<100 ! |
| concretum_donchian_trend@v1 | +d1_mom12_with | BTCUSD | H4 | 5Y | 8 | +10.2 | +1.271 ±1.829 | 3.272 | 2.3 | n<100 |
| concretum_donchian_trend@v1 | +d1_mom12_with | BTCUSD | H4 | 10Y | 16 | +50.3 | +3.146 ±5.265 | 4.483 | 8.9 | n<100 ! |
| concretum_donchian_trend@v1 | +d1_mom12_with | ETHUSD | H4 | 5Y | 10 | +5.3 | +0.534 ±1.319 | 1.788 | 3.6 | n<100 |
| concretum_donchian_trend@v1 | +d1_mom12_with | ETHUSD | H4 | 10Y | 17 | +50.0 | +2.940 ±5.297 | 4.144 | 6.6 | n<100 ! |
| concretum_donchian_trend@v1 | -d1_mom12_with | BTCUSD | H4 | 5Y | 3 | -4.3 | -1.432 ±0.722 | 0.0 | 4.3 | n<100 |
| concretum_donchian_trend@v1 | -d1_mom12_with | BTCUSD | H4 | 10Y | 6 | +8.1 | +1.351 ±4.588 | 2.134 | 7.1 | n<100 ! |
| concretum_donchian_trend@v1 | -d1_mom12_with | ETHUSD | H4 | 5Y | 4 | -0.2 | -0.046 ±1.114 | 0.914 | 1.6 | n<100 |
| concretum_donchian_trend@v1 | -d1_mom12_with | ETHUSD | H4 | 10Y | 7 | -5.6 | -0.799 ±0.933 | 0.259 | 7.0 | n<100 ! |

Data warnings:
- concretum_donchian_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
