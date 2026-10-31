# JOB auto-news-keltner_d1_trend-v7 | filter | keltner_d1_trend@v7 | 2026-10-31 08:38 UTC | 80 runs in 191s
Q: Does keltner_d1_trend@v7 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | 5Y | 319 | +161.0 | +0.505 ±0.306 | +2.53 | screen ✓ |
| keltner_d1_trend@v7 | base | 10Y | 602 | +156.0 | +0.259 ±0.196 | +2.06 | screen ✓ |
| keltner_d1_trend@v7 | +no_holiday_day | 5Y | 317 | +163.2 | +0.515 ±0.308 | +2.57 | screen ✓ |
| keltner_d1_trend@v7 | +no_holiday_day | 10Y | 597 | +159.6 | +0.267 ±0.197 | +2.11 | screen ✓ |
| keltner_d1_trend@v7 | -no_holiday_day | 5Y | 14 | +21.6 | +1.545 | +0.72 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | 10Y | 35 | +2.8 | +0.080 ±1.461 | +0.09 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | 5Y | 316 | +163.0 | +0.516 ±0.308 | +2.63 | screen ✓ |
| keltner_d1_trend@v7 | +no_opex_day | 10Y | 600 | +154.1 | +0.257 ±0.196 | +2.07 | screen ✓ |
| keltner_d1_trend@v7 | -no_opex_day | 5Y | 42 | +20.4 | +0.485 ±0.753 | +1.08 | n<100 screen ✓ |
| keltner_d1_trend@v7 | -no_opex_day | 10Y | 84 | +19.6 | +0.234 ±0.468 | +0.83 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 5Y | 43 | +37.5 | +0.872 ±1.014 | 2.261 | 8.0 | n<100 |
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 10Y | 70 | +69.4 | +0.991 ±0.794 | 2.447 | 8.1 | n<100 ! |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 5Y | 44 | +21.3 | +0.483 ±0.790 | 1.688 | 7.0 | n<100 |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 10Y | 78 | +27.7 | +0.355 ±0.533 | 1.513 | 10.2 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 5Y | 38 | +9.1 | +0.240 ±0.561 | 1.418 | 5.7 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 10Y | 82 | -6.1 | -0.075 ±0.315 | 0.888 | 19.3 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 5Y | 33 | +5.4 | +0.164 ±0.601 | 1.266 | 6.4 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 10Y | 72 | -7.9 | -0.110 ±0.333 | 0.839 | 19.8 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 5Y | 35 | +6.3 | +0.181 ±0.529 | 1.317 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 10Y | 79 | -12.6 | -0.160 ±0.332 | 0.772 | 24.8 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 5Y | 39 | +26.7 | +0.684 ±1.367 | 1.978 | 14.7 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 10Y | 78 | +22.7 | +0.291 ±0.758 | 1.385 | 26.2 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 5Y | 44 | +30.3 | +0.688 ±0.719 | 2.055 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 10Y | 73 | +30.9 | +0.424 ±0.533 | 1.541 | 16.1 | n<100 ! |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 5Y | 43 | +24.5 | +0.570 ±0.916 | 1.974 | 5.2 | n<100 |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 10Y | 70 | +32.0 | +0.458 ±0.652 | 1.795 | 11.1 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | BTCUSD | H4 | 5Y | 42 | +38.5 | +0.917 ±1.036 | 2.342 | 8.0 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | BTCUSD | H4 | 10Y | 68 | +73.5 | +1.082 ±0.809 | 2.681 | 8.0 | n<100 ! |
| keltner_d1_trend@v7 | +no_holiday_day | XAUUSD | H4 | 5Y | 44 | +21.3 | +0.483 ±0.790 | 1.688 | 7.0 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | XAUUSD | H4 | 10Y | 78 | +27.7 | +0.355 ±0.533 | 1.513 | 10.2 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | NAS100 | H4 | 5Y | 38 | +9.1 | +0.240 ±0.561 | 1.419 | 5.7 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | NAS100 | H4 | 10Y | 82 | -6.1 | -0.075 ±0.315 | 0.888 | 19.3 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | GER40 | H4 | 5Y | 32 | +6.5 | +0.204 ±0.617 | 1.338 | 5.3 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | GER40 | H4 | 10Y | 71 | -7.2 | -0.102 ±0.336 | 0.85 | 19.1 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | US500 | H4 | 5Y | 35 | +6.3 | +0.181 ±0.529 | 1.317 | 7.2 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | US500 | H4 | 10Y | 79 | -12.6 | -0.160 ±0.332 | 0.772 | 24.8 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | XAGUSD | H4 | 5Y | 39 | +26.7 | +0.684 ±1.367 | 1.978 | 14.7 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | XAGUSD | H4 | 10Y | 78 | +22.7 | +0.291 ±0.758 | 1.385 | 26.2 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | ETHUSD | H4 | 5Y | 44 | +30.3 | +0.688 ±0.719 | 2.055 | 7.2 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | ETHUSD | H4 | 10Y | 72 | +28.6 | +0.398 ±0.539 | 1.501 | 16.1 | n<100 ! |
| keltner_d1_trend@v7 | +no_holiday_day | USDJPY | H4 | 5Y | 43 | +24.5 | +0.570 ±0.916 | 1.974 | 5.2 | n<100 |
| keltner_d1_trend@v7 | +no_holiday_day | USDJPY | H4 | 10Y | 69 | +33.1 | +0.479 ±0.660 | 1.841 | 11.1 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | BTCUSD | H4 | 5Y | 4 | -4.1 | -1.028 ±0.017 | 0.0 | 4.1 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | BTCUSD | H4 | 10Y | 7 | -9.8 | -1.393 ±0.489 | 0.0 | 9.8 | n<100 ! |
| keltner_d1_trend@v7 | -no_holiday_day | XAUUSD | H4 | 5Y | 2 | +3.4 | +1.715 ±4.697 | 4.01 | 1.1 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | XAUUSD | H4 | 10Y | 3 | +2.9 | +0.962 ±2.982 | 2.712 | 1.7 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | NAS100 | H4 | 5Y | 1 | -1.0 | -1.039 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | NAS100 | H4 | 10Y | 3 | -3.0 | -1.012 ±0.037 | 0.0 | 3.0 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | GER40 | H4 | 5Y | 1 | -1.1 | -1.096 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | GER40 | H4 | 10Y | 4 | -2.3 | -0.570 ±1.027 | 0.361 | 2.5 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | US500 | H4 | 5Y | 2 | -2.1 | -1.042 ±0.032 | 0.0 | 2.1 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | US500 | H4 | 10Y | 6 | -6.2 | -1.035 ±0.338 | 0.0 | 6.2 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | XAGUSD | H4 | 5Y | 2 | +28.4 | +14.183 ±25.094 | 27.426 | 1.1 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | XAGUSD | H4 | 10Y | 3 | +27.1 | +9.038 ±16.778 | 12.663 | 2.3 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | ETHUSD | H4 | 5Y | 1 | -1.0 | -1.034 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | ETHUSD | H4 | 10Y | 5 | -2.1 | -0.427 ±1.122 | 0.518 | 4.4 | n<100 ! |
| keltner_d1_trend@v7 | -no_holiday_day | USDJPY | H4 | 5Y | 1 | -0.8 | -0.803 | 0.0 | 0.8 | n<100 |
| keltner_d1_trend@v7 | -no_holiday_day | USDJPY | H4 | 10Y | 4 | -3.8 | -0.943 ±0.081 | 0.0 | 3.8 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | BTCUSD | H4 | 5Y | 42 | +38.5 | +0.917 ±1.036 | 2.341 | 8.0 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | BTCUSD | H4 | 10Y | 69 | +70.4 | +1.020 ±0.804 | 2.501 | 8.1 | n<100 ! |
| keltner_d1_trend@v7 | +no_opex_day | XAUUSD | H4 | 5Y | 44 | +21.3 | +0.484 ±0.790 | 1.689 | 7.0 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | XAUUSD | H4 | 10Y | 79 | +26.3 | +0.333 ±0.527 | 1.479 | 10.2 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | NAS100 | H4 | 5Y | 38 | +8.7 | +0.229 ±0.561 | 1.399 | 5.7 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | NAS100 | H4 | 10Y | 81 | -5.0 | -0.062 ±0.318 | 0.906 | 17.7 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | GER40 | H4 | 5Y | 33 | +5.6 | +0.169 ±0.604 | 1.274 | 6.4 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | GER40 | H4 | 10Y | 73 | -8.7 | -0.120 ±0.330 | 0.826 | 20.8 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | US500 | H4 | 5Y | 33 | +7.4 | +0.225 ±0.520 | 1.42 | 6.1 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | US500 | H4 | 10Y | 77 | -11.5 | -0.149 ±0.329 | 0.783 | 23.7 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | XAGUSD | H4 | 5Y | 39 | +26.7 | +0.685 ±1.370 | 1.959 | 14.7 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | XAGUSD | H4 | 10Y | 78 | +20.8 | +0.267 ±0.758 | 1.35 | 28.1 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | ETHUSD | H4 | 5Y | 44 | +30.3 | +0.688 ±0.719 | 2.055 | 7.2 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | ETHUSD | H4 | 10Y | 72 | +31.9 | +0.443 ±0.539 | 1.568 | 15.1 | n<100 ! |
| keltner_d1_trend@v7 | +no_opex_day | USDJPY | H4 | 5Y | 43 | +24.5 | +0.570 ±0.916 | 1.974 | 5.2 | n<100 |
| keltner_d1_trend@v7 | +no_opex_day | USDJPY | H4 | 10Y | 71 | +29.9 | +0.421 ±0.644 | 1.707 | 11.1 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | BTCUSD | H4 | 5Y | 6 | +9.8 | +1.635 ±4.122 | 3.261 | 3.1 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | BTCUSD | H4 | 10Y | 7 | +8.8 | +1.256 ±3.539 | 2.642 | 3.1 | n<100 ! |
| keltner_d1_trend@v7 | -no_opex_day | XAUUSD | H4 | 5Y | 7 | +1.2 | +0.165 ±1.267 | 1.283 | 3.0 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | XAUUSD | H4 | 10Y | 16 | -4.1 | -0.257 ±0.696 | 0.67 | 8.3 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | NAS100 | H4 | 5Y | 2 | -0.3 | -0.171 ±1.368 | 0.66 | 1.0 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | NAS100 | H4 | 10Y | 10 | -1.9 | -0.190 ±0.837 | 0.755 | 5.0 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | GER40 | H4 | 5Y | 5 | +2.3 | +0.456 ±1.843 | 1.705 | 2.2 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | GER40 | H4 | 10Y | 13 | +0.3 | +0.026 ±0.875 | 1.035 | 6.4 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | US500 | H4 | 5Y | 5 | +2.6 | +0.520 ±2.444 | 1.676 | 2.2 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | US500 | H4 | 10Y | 10 | +5.5 | +0.545 ±1.413 | 1.823 | 5.0 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | XAGUSD | H4 | 5Y | 5 | +6.3 | +1.256 ±2.361 | 3.8 | 2.2 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | XAGUSD | H4 | 10Y | 10 | +16.9 | +1.694 ±1.967 | 4.63 | 2.4 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | ETHUSD | H4 | 5Y | 5 | +0.6 | +0.114 ±1.272 | 1.172 | 2.2 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | ETHUSD | H4 | 10Y | 7 | -2.3 | -0.330 ±1.010 | 0.626 | 5.1 | n<100 ! |
| keltner_d1_trend@v7 | -no_opex_day | USDJPY | H4 | 5Y | 7 | -2.0 | -0.281 ±0.631 | 0.542 | 3.4 | n<100 |
| keltner_d1_trend@v7 | -no_opex_day | USDJPY | H4 | 10Y | 11 | -3.6 | -0.324 ±0.436 | 0.435 | 3.6 | n<100 |

Data warnings:
- keltner_d1_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|+no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|+no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|-no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|-no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|+no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|+no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|-no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|-no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
