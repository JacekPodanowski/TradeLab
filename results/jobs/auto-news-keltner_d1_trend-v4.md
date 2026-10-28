# JOB auto-news-keltner_d1_trend-v4 | filter | keltner_d1_trend@v4 | 2026-10-27 23:45 UTC | 80 runs in 545s
Q: Does keltner_d1_trend@v4 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | 5Y | 221 | +33.5 | +0.151 ±0.176 | +1.39 | screen ✓ |
| keltner_d1_trend@v4 | base | 10Y | 400 | +21.5 | +0.054 ±0.120 | +0.73 |  |
| keltner_d1_trend@v4 | +no_holiday_day | 5Y | 221 | +33.4 | +0.151 ±0.176 | +1.39 | screen ✓ |
| keltner_d1_trend@v4 | +no_holiday_day | 10Y | 400 | +21.3 | +0.053 ±0.120 | +0.72 |  |
| keltner_d1_trend@v4 | -no_holiday_day | 5Y | 14 | +0.6 | +0.045 | +0.09 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | 10Y | 25 | -4.7 | -0.189 | -0.64 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | 5Y | 218 | +33.0 | +0.151 ±0.175 | +1.40 | screen ✓ |
| keltner_d1_trend@v4 | +no_opex_day | 10Y | 397 | +19.9 | +0.050 ±0.120 | +0.68 |  |
| keltner_d1_trend@v4 | -no_opex_day | 5Y | 45 | +1.4 | +0.032 ±0.380 | +0.14 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | 10Y | 68 | -4.1 | -0.060 ±0.292 | -0.34 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 5Y | 29 | +14.4 | +0.498 ±0.607 | 2.274 | 4.4 | n<100 |
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 10Y | 45 | +25.4 | +0.565 ±0.490 | 2.509 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 5Y | 34 | +2.9 | +0.086 ±0.440 | 1.184 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 10Y | 51 | +5.2 | +0.102 ±0.334 | 1.228 | 5.5 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 5Y | 25 | +2.7 | +0.108 ±0.330 | 1.337 | 1.9 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 10Y | 51 | -6.5 | -0.128 ±0.198 | 0.684 | 10.4 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 5Y | 25 | -2.1 | -0.082 ±0.359 | 0.811 | 6.4 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 10Y | 48 | -7.3 | -0.152 ±0.218 | 0.649 | 11.6 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 5Y | 20 | +1.6 | +0.078 ±0.385 | 1.234 | 2.5 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 10Y | 49 | -7.0 | -0.142 ±0.276 | 0.69 | 13.9 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.629 | 1.908 | 4.7 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 10Y | 50 | +8.5 | +0.170 ±0.423 | 1.386 | 6.7 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 5Y | 29 | -1.5 | -0.050 ±0.392 | 0.892 | 5.3 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 10Y | 54 | -0.7 | -0.012 ±0.296 | 0.976 | 6.8 | n<100 ! |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 5Y | 31 | +6.2 | +0.201 ±0.603 | 1.47 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 10Y | 52 | +3.8 | +0.073 ±0.391 | 1.165 | 6.9 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | BTCUSD | H4 | 5Y | 29 | +14.4 | +0.498 ±0.607 | 2.274 | 4.4 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | BTCUSD | H4 | 10Y | 45 | +25.4 | +0.565 ±0.490 | 2.509 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | +no_holiday_day | XAUUSD | H4 | 5Y | 34 | +2.9 | +0.086 ±0.440 | 1.184 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | XAUUSD | H4 | 10Y | 51 | +5.2 | +0.102 ±0.334 | 1.228 | 5.5 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | NAS100 | H4 | 5Y | 25 | +2.7 | +0.108 ±0.330 | 1.337 | 1.9 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | NAS100 | H4 | 10Y | 51 | -6.5 | -0.128 ±0.198 | 0.684 | 10.4 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | GER40 | H4 | 5Y | 25 | -2.1 | -0.082 ±0.359 | 0.811 | 6.4 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | GER40 | H4 | 10Y | 48 | -7.3 | -0.152 ±0.218 | 0.649 | 11.6 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | US500 | H4 | 5Y | 20 | +1.6 | +0.078 ±0.385 | 1.234 | 2.5 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | US500 | H4 | 10Y | 49 | -7.0 | -0.142 ±0.276 | 0.69 | 13.9 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | XAGUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.629 | 1.908 | 4.7 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | XAGUSD | H4 | 10Y | 50 | +8.5 | +0.170 ±0.423 | 1.386 | 6.7 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | ETHUSD | H4 | 5Y | 29 | -1.5 | -0.052 ±0.392 | 0.888 | 5.3 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | ETHUSD | H4 | 10Y | 54 | -0.8 | -0.015 ±0.296 | 0.969 | 6.8 | n<100 ! |
| keltner_d1_trend@v4 | +no_holiday_day | USDJPY | H4 | 5Y | 31 | +6.2 | +0.201 ±0.603 | 1.47 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +no_holiday_day | USDJPY | H4 | 10Y | 52 | +3.8 | +0.073 ±0.391 | 1.165 | 6.9 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | BTCUSD | H4 | 5Y | 2 | -2.0 | -1.014 ±0.019 | 0.0 | 2.0 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | BTCUSD | H4 | 10Y | 2 | -2.0 | -1.014 ±0.019 | 0.0 | 2.0 | n<100 ! |
| keltner_d1_trend@v4 | -no_holiday_day | XAUUSD | H4 | 5Y | 2 | +4.8 | +2.409 ±4.662 | 12.311 | 0.4 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | XAUUSD | H4 | 10Y | 4 | +4.0 | +1.004 ±2.324 | 4.274 | 1.2 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | NAS100 | H4 | 5Y | 3 | -2.6 | -0.851 ±0.139 | 0.0 | 2.6 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | NAS100 | H4 | 10Y | 5 | -4.5 | -0.901 ±0.105 | 0.0 | 4.5 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | GER40 | H4 | 5Y | 1 | -1.0 | -1.027 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | GER40 | H4 | 10Y | 1 | -1.0 | -1.027 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | US500 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | US500 | H4 | 10Y | 1 | -1.1 | -1.077 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | XAGUSD | H4 | 5Y | 2 | +2.7 | +1.367 ±3.512 | 4.559 | 0.8 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | XAGUSD | H4 | 10Y | 4 | +2.0 | +0.510 ±1.650 | 2.394 | 1.5 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | ETHUSD | H4 | 5Y | 1 | -0.1 | -0.071 | 0.0 | 0.1 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | ETHUSD | H4 | 10Y | 4 | -0.3 | -0.067 ±0.499 | 0.711 | 0.9 | n<100 ! |
| keltner_d1_trend@v4 | -no_holiday_day | USDJPY | H4 | 5Y | 3 | -1.2 | -0.416 ±0.634 | 0.198 | 1.6 | n<100 |
| keltner_d1_trend@v4 | -no_holiday_day | USDJPY | H4 | 10Y | 4 | -1.9 | -0.470 ±0.457 | 0.141 | 1.9 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | BTCUSD | H4 | 5Y | 29 | +13.0 | +0.449 ±0.569 | 2.126 | 4.4 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | BTCUSD | H4 | 10Y | 45 | +24.0 | +0.533 ±0.471 | 2.405 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | +no_opex_day | XAUUSD | H4 | 5Y | 34 | +2.5 | +0.074 ±0.442 | 1.156 | 5.0 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | XAUUSD | H4 | 10Y | 51 | +4.8 | +0.094 ±0.335 | 1.207 | 5.9 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | NAS100 | H4 | 5Y | 25 | +2.2 | +0.090 ±0.330 | 1.274 | 2.1 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | NAS100 | H4 | 10Y | 51 | -7.1 | -0.140 ±0.197 | 0.657 | 10.5 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | GER40 | H4 | 5Y | 23 | -0.1 | -0.003 ±0.378 | 0.993 | 4.4 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | GER40 | H4 | 10Y | 46 | -5.3 | -0.115 ±0.223 | 0.718 | 9.6 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | US500 | H4 | 5Y | 20 | +1.5 | +0.076 ±0.385 | 1.228 | 2.6 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | US500 | H4 | 10Y | 49 | -7.0 | -0.143 ±0.276 | 0.688 | 14.0 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | XAGUSD | H4 | 5Y | 28 | +8.3 | +0.298 ±0.634 | 1.772 | 5.2 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | XAGUSD | H4 | 10Y | 50 | +6.7 | +0.135 ±0.426 | 1.287 | 7.3 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | ETHUSD | H4 | 5Y | 28 | -0.8 | -0.030 ±0.405 | 0.935 | 5.3 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | ETHUSD | H4 | 10Y | 53 | -0.0 | -0.001 ±0.301 | 0.999 | 6.8 | n<100 ! |
| keltner_d1_trend@v4 | +no_opex_day | USDJPY | H4 | 5Y | 31 | +6.2 | +0.200 ±0.603 | 1.469 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +no_opex_day | USDJPY | H4 | 10Y | 52 | +3.8 | +0.073 ±0.391 | 1.164 | 6.9 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | BTCUSD | H4 | 5Y | 6 | +3.7 | +0.625 ±2.125 | 2.134 | 2.2 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | BTCUSD | H4 | 10Y | 6 | +3.7 | +0.625 ±2.125 | 2.134 | 2.2 | n<100 ! |
| keltner_d1_trend@v4 | -no_opex_day | XAUUSD | H4 | 5Y | 6 | +0.9 | +0.157 ±1.273 | 1.312 | 3.0 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | XAUUSD | H4 | 10Y | 6 | +0.9 | +0.157 ±1.273 | 1.312 | 3.0 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | NAS100 | H4 | 5Y | 7 | -2.1 | -0.295 ±0.379 | 0.318 | 2.3 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | NAS100 | H4 | 10Y | 13 | -3.6 | -0.276 ±0.271 | 0.34 | 3.8 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | GER40 | H4 | 5Y | 5 | +1.1 | +0.214 ±1.404 | 1.403 | 2.7 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | GER40 | H4 | 10Y | 7 | +1.2 | +0.165 ±1.007 | 1.353 | 2.6 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | US500 | H4 | 5Y | 7 | -1.8 | -0.255 ±0.336 | 0.326 | 1.8 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | US500 | H4 | 10Y | 11 | -3.0 | -0.268 ±0.374 | 0.437 | 3.4 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | XAGUSD | H4 | 5Y | 6 | -0.0 | -0.001 ±0.969 | 0.997 | 2.9 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | XAGUSD | H4 | 10Y | 11 | +2.5 | +0.226 ±0.929 | 1.449 | 2.9 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | ETHUSD | H4 | 5Y | 3 | +0.1 | +0.026 ±1.343 | 1.049 | 1.6 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | ETHUSD | H4 | 10Y | 7 | -3.4 | -0.489 ±0.626 | 0.325 | 3.5 | n<100 ! |
| keltner_d1_trend@v4 | -no_opex_day | USDJPY | H4 | 5Y | 5 | -0.5 | -0.108 ±0.313 | 0.516 | 1.1 | n<100 |
| keltner_d1_trend@v4 | -no_opex_day | USDJPY | H4 | 10Y | 7 | -2.5 | -0.354 ±0.341 | 0.189 | 2.5 | n<100 |

Data warnings:
- keltner_d1_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|+no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|+no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|-no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|-no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|+no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|+no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|-no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|-no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
