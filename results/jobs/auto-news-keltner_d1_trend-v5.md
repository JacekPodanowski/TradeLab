# JOB auto-news-keltner_d1_trend-v5 | filter | keltner_d1_trend@v5 | 2026-10-28 01:47 UTC | 80 runs in 498s
Q: Does keltner_d1_trend@v5 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | 5Y | 170 | +58.7 | +0.345 ±0.288 | +1.90 | screen ✓ |
| keltner_d1_trend@v5 | base | 10Y | 299 | +56.7 | +0.190 ±0.186 | +1.62 | screen ✓ |
| keltner_d1_trend@v5 | +no_holiday_day | 5Y | 170 | +58.7 | +0.345 ±0.288 | +1.90 | screen ✓ |
| keltner_d1_trend@v5 | +no_holiday_day | 10Y | 299 | +56.7 | +0.190 ±0.186 | +1.62 | screen ✓ |
| keltner_d1_trend@v5 | -no_holiday_day | 5Y | 11 | +15.3 | +1.387 | +0.78 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | 10Y | 19 | +11.0 | +0.581 | +0.56 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | 5Y | 169 | +57.4 | +0.340 ±0.289 | +1.92 | screen ✓ |
| keltner_d1_trend@v5 | +no_opex_day | 10Y | 298 | +54.7 | +0.184 ±0.186 | +1.60 | screen ✓ |
| keltner_d1_trend@v5 | -no_opex_day | 5Y | 26 | +9.5 | +0.367 | +0.97 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | 10Y | 41 | +9.3 | +0.226 ±0.446 | +0.86 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 5Y | 25 | +13.8 | +0.554 ±0.796 | 2.136 | 2.7 | n<100 |
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 10Y | 39 | +21.0 | +0.540 ±0.615 | 2.144 | 4.5 | n<100 ! |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 5Y | 29 | +3.7 | +0.127 ±0.527 | 1.245 | 5.6 | n<100 |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 10Y | 42 | +5.6 | +0.134 ±0.419 | 1.258 | 8.8 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.26 | 4.3 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 10Y | 55 | -3.7 | -0.067 ±0.216 | 0.842 | 7.5 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 5Y | 26 | -4.1 | -0.157 ±0.354 | 0.669 | 6.6 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 10Y | 39 | -7.7 | -0.197 ±0.276 | 0.612 | 10.2 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 5Y | 17 | +4.5 | +0.264 ±0.576 | 1.691 | 3.2 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 10Y | 48 | -1.6 | -0.034 ±0.323 | 0.93 | 9.9 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 5Y | 14 | +23.5 | +1.682 ±2.335 | 6.551 | 2.5 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 10Y | 23 | +18.7 | +0.813 ±1.457 | 2.843 | 7.5 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 5Y | 14 | +0.2 | +0.013 ±0.725 | 1.024 | 4.4 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 10Y | 30 | +9.3 | +0.310 ±0.538 | 1.584 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 5Y | 20 | +14.6 | +0.729 ±0.923 | 3.248 | 2.9 | n<100 |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 10Y | 23 | +15.0 | +0.654 ±0.804 | 3.296 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | BTCUSD | H4 | 5Y | 25 | +13.8 | +0.554 ±0.796 | 2.138 | 2.7 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | BTCUSD | H4 | 10Y | 39 | +21.1 | +0.540 ±0.615 | 2.145 | 4.5 | n<100 ! |
| keltner_d1_trend@v5 | +no_holiday_day | XAUUSD | H4 | 5Y | 29 | +3.7 | +0.127 ±0.527 | 1.245 | 5.6 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | XAUUSD | H4 | 10Y | 42 | +5.6 | +0.134 ±0.419 | 1.258 | 8.8 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.261 | 4.3 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | NAS100 | H4 | 10Y | 55 | -3.7 | -0.067 ±0.216 | 0.842 | 7.5 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | GER40 | H4 | 5Y | 26 | -4.1 | -0.157 ±0.354 | 0.669 | 6.6 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | GER40 | H4 | 10Y | 39 | -7.7 | -0.197 ±0.276 | 0.612 | 10.2 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | US500 | H4 | 5Y | 17 | +4.5 | +0.264 ±0.576 | 1.691 | 3.2 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | US500 | H4 | 10Y | 48 | -1.6 | -0.034 ±0.323 | 0.93 | 9.9 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | XAGUSD | H4 | 5Y | 14 | +23.5 | +1.682 ±2.335 | 6.551 | 2.5 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | XAGUSD | H4 | 10Y | 23 | +18.7 | +0.813 ±1.457 | 2.843 | 7.5 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | ETHUSD | H4 | 5Y | 14 | +0.2 | +0.013 ±0.725 | 1.024 | 4.4 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | ETHUSD | H4 | 10Y | 30 | +9.3 | +0.310 ±0.538 | 1.584 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | +no_holiday_day | USDJPY | H4 | 5Y | 20 | +14.6 | +0.729 ±0.923 | 3.248 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +no_holiday_day | USDJPY | H4 | 10Y | 23 | +15.0 | +0.654 ±0.804 | 3.296 | 2.9 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | BTCUSD | H4 | 5Y | 4 | -2.8 | -0.701 ±0.459 | 0.045 | 2.8 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | BTCUSD | H4 | 10Y | 5 | -2.9 | -0.573 ±0.414 | 0.044 | 2.9 | n<100 ! |
| keltner_d1_trend@v5 | -no_holiday_day | XAUUSD | H4 | 5Y | 2 | +2.0 | +1.009 ±2.999 | 3.479 | 0.8 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | XAUUSD | H4 | 10Y | 3 | +1.7 | +0.564 ±1.880 | 2.481 | 1.1 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | NAS100 | H4 | 5Y | 1 | -1.0 | -1.025 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | NAS100 | H4 | 10Y | 2 | -1.1 | -0.555 ±0.773 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | US500 | H4 | 5Y | 1 | -0.9 | -0.932 | 0.0 | 0.9 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | US500 | H4 | 10Y | 4 | -3.0 | -0.743 ±0.364 | 0.0 | 3.0 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | XAGUSD | H4 | 5Y | 2 | +18.5 | +9.244 ±16.218 | 31.018 | 0.6 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | XAGUSD | H4 | 10Y | 2 | +18.5 | +9.244 ±16.218 | 31.018 | 0.6 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | ETHUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | ETHUSD | H4 | 10Y | 2 | -1.7 | -0.849 ±0.335 | 0.0 | 1.7 | n<100 ! |
| keltner_d1_trend@v5 | -no_holiday_day | USDJPY | H4 | 5Y | 1 | -0.5 | -0.488 | 0.0 | 0.5 | n<100 |
| keltner_d1_trend@v5 | -no_holiday_day | USDJPY | H4 | 10Y | 1 | -0.5 | -0.488 | 0.0 | 0.5 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | BTCUSD | H4 | 5Y | 25 | +13.5 | +0.542 ±0.799 | 2.086 | 2.7 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | BTCUSD | H4 | 10Y | 39 | +20.8 | +0.532 ±0.616 | 2.111 | 4.5 | n<100 ! |
| keltner_d1_trend@v5 | +no_opex_day | XAUUSD | H4 | 5Y | 29 | +3.7 | +0.127 ±0.527 | 1.245 | 5.6 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | XAUUSD | H4 | 10Y | 42 | +5.5 | +0.132 ±0.420 | 1.254 | 8.8 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.26 | 4.3 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | NAS100 | H4 | 10Y | 55 | -3.9 | -0.071 ±0.216 | 0.835 | 7.7 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | GER40 | H4 | 5Y | 26 | -3.8 | -0.147 ±0.364 | 0.69 | 6.6 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | GER40 | H4 | 10Y | 39 | -7.5 | -0.193 ±0.281 | 0.622 | 10.3 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | US500 | H4 | 5Y | 16 | +4.0 | +0.249 ±0.528 | 1.705 | 3.2 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | US500 | H4 | 10Y | 47 | -2.1 | -0.045 ±0.313 | 0.905 | 9.9 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | XAGUSD | H4 | 5Y | 14 | +22.8 | +1.626 ±2.346 | 5.53 | 3.2 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | XAGUSD | H4 | 10Y | 23 | +17.9 | +0.779 ±1.461 | 2.639 | 8.3 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | ETHUSD | H4 | 5Y | 14 | +0.2 | +0.013 ±0.725 | 1.024 | 4.4 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | ETHUSD | H4 | 10Y | 30 | +9.3 | +0.310 ±0.538 | 1.584 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | +no_opex_day | USDJPY | H4 | 5Y | 20 | +14.6 | +0.729 ±0.923 | 3.248 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +no_opex_day | USDJPY | H4 | 10Y | 23 | +14.7 | +0.640 ±0.805 | 3.162 | 2.9 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | BTCUSD | H4 | 5Y | 5 | +4.7 | +0.946 ±2.523 | 3.035 | 2.3 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | BTCUSD | H4 | 10Y | 5 | +4.7 | +0.946 ±2.523 | 3.035 | 2.3 | n<100 ! |
| keltner_d1_trend@v5 | -no_opex_day | XAUUSD | H4 | 5Y | 6 | +1.4 | +0.229 ±0.904 | 1.71 | 1.4 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | XAUUSD | H4 | 10Y | 9 | -0.8 | -0.084 ±0.647 | 0.814 | 3.5 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | NAS100 | H4 | 5Y | 1 | -1.0 | -1.036 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | NAS100 | H4 | 10Y | 4 | -3.5 | -0.881 ±0.181 | 0.0 | 3.5 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | GER40 | H4 | 5Y | 4 | -0.1 | -0.036 ±1.581 | 0.951 | 2.0 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | GER40 | H4 | 10Y | 7 | +0.1 | +0.021 ±1.002 | 1.032 | 2.5 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | US500 | H4 | 5Y | 3 | +2.6 | +0.873 ±2.332 | 3.416 | 1.1 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | US500 | H4 | 10Y | 6 | +5.4 | +0.895 ±1.288 | 3.807 | 1.1 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | XAGUSD | H4 | 5Y | 3 | +3.1 | +1.023 ±2.255 | 5.425 | 0.7 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | XAGUSD | H4 | 10Y | 4 | +3.8 | +0.956 ±1.598 | 6.515 | 0.7 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | ETHUSD | H4 | 5Y | 1 | -0.7 | -0.726 | 0.0 | 0.7 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | ETHUSD | H4 | 10Y | 2 | -0.2 | -0.112 ±1.010 | 0.691 | 0.7 | n<100 ! |
| keltner_d1_trend@v5 | -no_opex_day | USDJPY | H4 | 5Y | 3 | -0.4 | -0.117 ±0.976 | 0.742 | 1.4 | n<100 |
| keltner_d1_trend@v5 | -no_opex_day | USDJPY | H4 | 10Y | 4 | -0.3 | -0.075 ±0.694 | 0.78 | 1.4 | n<100 |

Data warnings:
- keltner_d1_trend@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|+no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|+no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|-no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|-no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|+no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|+no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|-no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|-no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
