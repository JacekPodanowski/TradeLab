# JOB auto-news-keltner_d1_trend-v6 | filter | keltner_d1_trend@v6 | 2026-10-28 10:09 UTC | 80 runs in 204s
Q: Does keltner_d1_trend@v6 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | 5Y | 203 | +24.7 | +0.121 ±0.149 | +1.27 | screen ✓ |
| keltner_d1_trend@v6 | base | 10Y | 375 | +36.9 | +0.098 ±0.134 | +1.15 | screen ✓ |
| keltner_d1_trend@v6 | +no_holiday_day | 5Y | 202 | +25.5 | +0.126 ±0.149 | +1.31 | screen ✓ |
| keltner_d1_trend@v6 | +no_holiday_day | 10Y | 372 | +42.2 | +0.113 ±0.137 | +1.31 | screen ✓ |
| keltner_d1_trend@v6 | -no_holiday_day | 5Y | 14 | +2.8 | +0.201 | +0.26 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | 10Y | 34 | -1.0 | -0.031 ±0.581 | -0.09 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | 5Y | 203 | +23.3 | +0.115 ±0.149 | +1.20 | screen ✓ |
| keltner_d1_trend@v6 | +no_opex_day | 10Y | 375 | +27.4 | +0.073 ±0.132 | +0.87 | screen ✓ |
| keltner_d1_trend@v6 | -no_opex_day | 5Y | 41 | +7.1 | +0.173 ±0.316 | +0.90 | n<100 screen ✓ |
| keltner_d1_trend@v6 | -no_opex_day | 10Y | 77 | +8.3 | +0.107 ±0.240 | +0.73 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 5Y | 28 | -0.2 | -0.006 ±0.462 | 0.988 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 10Y | 45 | +18.4 | +0.409 ±0.655 | 1.727 | 5.7 | n<100 ! |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 5Y | 27 | +3.5 | +0.130 ±0.389 | 1.28 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 10Y | 48 | +4.1 | +0.085 ±0.291 | 1.174 | 7.6 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 5Y | 27 | +0.2 | +0.008 ±0.316 | 1.018 | 4.2 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 10Y | 55 | -5.3 | -0.097 ±0.200 | 0.78 | 8.9 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 5Y | 24 | -1.5 | -0.063 ±0.352 | 0.867 | 5.1 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 10Y | 47 | -5.3 | -0.112 ±0.217 | 0.75 | 9.6 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 5Y | 25 | -0.8 | -0.030 ±0.299 | 0.925 | 4.3 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 10Y | 52 | -6.0 | -0.115 ±0.187 | 0.72 | 9.4 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 5Y | 21 | +7.6 | +0.362 ±0.661 | 1.831 | 5.3 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 10Y | 41 | +10.4 | +0.253 ±0.441 | 1.547 | 7.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 5Y | 27 | +4.2 | +0.154 ±0.456 | 1.315 | 3.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 10Y | 40 | +13.8 | +0.344 ±0.618 | 1.613 | 8.1 | n<100 ! |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 5Y | 24 | +11.6 | +0.483 ±0.421 | 3.07 | 1.5 | n<100 |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 10Y | 47 | +6.8 | +0.145 ±0.314 | 1.362 | 8.7 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | BTCUSD | H4 | 5Y | 28 | -0.2 | -0.006 ±0.462 | 0.988 | 5.4 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | BTCUSD | H4 | 10Y | 44 | +21.9 | +0.499 ±0.690 | 1.921 | 5.4 | n<100 ! |
| keltner_d1_trend@v6 | +no_holiday_day | XAUUSD | H4 | 5Y | 27 | +3.5 | +0.130 ±0.389 | 1.28 | 5.4 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | XAUUSD | H4 | 10Y | 48 | +4.1 | +0.085 ±0.291 | 1.174 | 7.6 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | NAS100 | H4 | 5Y | 27 | +0.2 | +0.008 ±0.316 | 1.019 | 4.2 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | NAS100 | H4 | 10Y | 55 | -5.3 | -0.097 ±0.200 | 0.78 | 8.9 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | GER40 | H4 | 5Y | 23 | -0.7 | -0.031 ±0.364 | 0.932 | 4.3 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | GER40 | H4 | 10Y | 46 | -4.5 | -0.097 ±0.220 | 0.78 | 8.8 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | US500 | H4 | 5Y | 25 | -0.8 | -0.030 ±0.299 | 0.925 | 4.3 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | US500 | H4 | 10Y | 52 | -6.0 | -0.115 ±0.187 | 0.72 | 9.4 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | XAGUSD | H4 | 5Y | 21 | +7.6 | +0.362 ±0.661 | 1.831 | 5.3 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | XAGUSD | H4 | 10Y | 41 | +10.4 | +0.253 ±0.441 | 1.547 | 7.9 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | ETHUSD | H4 | 5Y | 27 | +4.2 | +0.154 ±0.456 | 1.315 | 3.9 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | ETHUSD | H4 | 10Y | 40 | +13.8 | +0.344 ±0.618 | 1.613 | 8.1 | n<100 ! |
| keltner_d1_trend@v6 | +no_holiday_day | USDJPY | H4 | 5Y | 24 | +11.6 | +0.483 ±0.421 | 3.07 | 1.5 | n<100 |
| keltner_d1_trend@v6 | +no_holiday_day | USDJPY | H4 | 10Y | 46 | +7.8 | +0.170 ±0.318 | 1.439 | 8.7 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | BTCUSD | H4 | 5Y | 4 | -3.6 | -0.898 ±0.294 | 0.0 | 3.6 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | BTCUSD | H4 | 10Y | 7 | -6.2 | -0.883 ±0.174 | 0.0 | 6.2 | n<100 ! |
| keltner_d1_trend@v6 | -no_holiday_day | XAUUSD | H4 | 5Y | 2 | +1.7 | +0.834 ±3.240 | 2.47 | 1.1 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | XAUUSD | H4 | 10Y | 3 | +0.2 | +0.061 ±2.262 | 1.07 | 2.6 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | NAS100 | H4 | 5Y | 1 | -1.0 | -1.025 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | NAS100 | H4 | 10Y | 3 | +0.9 | +0.300 ±1.092 | 1.879 | 1.0 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | GER40 | H4 | 5Y | 1 | -0.8 | -0.802 | 0.0 | 0.8 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | GER40 | H4 | 10Y | 4 | -0.1 | -0.027 ±0.840 | 0.938 | 0.9 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | US500 | H4 | 5Y | 2 | -0.7 | -0.326 ±1.262 | 0.404 | 1.1 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | US500 | H4 | 10Y | 6 | -0.9 | -0.147 ±0.607 | 0.667 | 1.6 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | XAGUSD | H4 | 5Y | 2 | +9.1 | +4.535 ±8.863 | 11.634 | 0.9 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | XAGUSD | H4 | 10Y | 3 | +8.2 | +2.741 ±5.907 | 5.837 | 1.7 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | ETHUSD | H4 | 5Y | 1 | -1.1 | -1.120 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | ETHUSD | H4 | 10Y | 4 | -2.8 | -0.691 ±0.873 | 0.156 | 2.8 | n<100 ! |
| keltner_d1_trend@v6 | -no_holiday_day | USDJPY | H4 | 5Y | 1 | -0.7 | -0.734 | 0.0 | 0.7 | n<100 |
| keltner_d1_trend@v6 | -no_holiday_day | USDJPY | H4 | 10Y | 4 | -0.4 | -0.106 ±1.285 | 0.84 | 1.9 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | BTCUSD | H4 | 5Y | 28 | -0.2 | -0.006 ±0.462 | 0.989 | 5.3 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | BTCUSD | H4 | 10Y | 45 | +18.4 | +0.410 ±0.655 | 1.728 | 5.7 | n<100 ! |
| keltner_d1_trend@v6 | +no_opex_day | XAUUSD | H4 | 5Y | 27 | +2.2 | +0.080 ±0.393 | 1.163 | 5.4 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | XAUUSD | H4 | 10Y | 48 | +2.2 | +0.045 ±0.291 | 1.09 | 8.2 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | NAS100 | H4 | 5Y | 27 | +0.2 | +0.008 ±0.316 | 1.018 | 4.2 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | NAS100 | H4 | 10Y | 55 | -5.7 | -0.104 ±0.201 | 0.767 | 9.3 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | GER40 | H4 | 5Y | 24 | -1.5 | -0.063 ±0.352 | 0.867 | 5.1 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | GER40 | H4 | 10Y | 47 | -6.1 | -0.130 ±0.215 | 0.712 | 10.4 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | US500 | H4 | 5Y | 25 | -0.8 | -0.030 ±0.299 | 0.925 | 4.3 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | US500 | H4 | 10Y | 52 | -6.0 | -0.116 ±0.187 | 0.718 | 9.5 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | XAGUSD | H4 | 5Y | 21 | +7.6 | +0.362 ±0.661 | 1.831 | 5.3 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | XAGUSD | H4 | 10Y | 41 | +4.1 | +0.100 ±0.385 | 1.21 | 10.7 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | ETHUSD | H4 | 5Y | 27 | +4.2 | +0.154 ±0.456 | 1.315 | 3.9 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | ETHUSD | H4 | 10Y | 40 | +13.8 | +0.344 ±0.618 | 1.613 | 8.1 | n<100 ! |
| keltner_d1_trend@v6 | +no_opex_day | USDJPY | H4 | 5Y | 24 | +11.6 | +0.483 ±0.421 | 3.07 | 1.5 | n<100 |
| keltner_d1_trend@v6 | +no_opex_day | USDJPY | H4 | 10Y | 47 | +6.8 | +0.145 ±0.314 | 1.362 | 8.7 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | BTCUSD | H4 | 5Y | 6 | +3.6 | +0.607 ±1.593 | 2.001 | 1.5 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | BTCUSD | H4 | 10Y | 7 | +2.4 | +0.342 ±1.415 | 1.491 | 2.3 | n<100 ! |
| keltner_d1_trend@v6 | -no_opex_day | XAUUSD | H4 | 5Y | 6 | +6.3 | +1.046 ±0.642 | - | 0.0 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | XAUUSD | H4 | 10Y | 14 | +2.9 | +0.206 ±0.507 | 1.567 | 4.4 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | NAS100 | H4 | 5Y | 2 | +0.1 | +0.066 ±1.032 | 1.235 | 0.6 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | NAS100 | H4 | 10Y | 8 | +4.2 | +0.528 ±0.467 | 3.993 | 0.8 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | GER40 | H4 | 5Y | 5 | -2.7 | -0.543 ±0.608 | 0.232 | 2.7 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | GER40 | H4 | 10Y | 12 | -4.3 | -0.362 ±0.401 | 0.407 | 5.0 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | US500 | H4 | 5Y | 5 | +2.7 | +0.539 ±0.939 | 2.766 | 0.9 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | US500 | H4 | 10Y | 8 | +4.5 | +0.557 ±0.564 | 3.919 | 0.9 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | XAGUSD | H4 | 5Y | 5 | -0.4 | -0.079 ±0.589 | 0.791 | 1.9 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | XAGUSD | H4 | 10Y | 10 | +7.0 | +0.699 ±1.002 | 3.304 | 1.9 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | ETHUSD | H4 | 5Y | 5 | -1.8 | -0.368 ±0.483 | 0.247 | 2.4 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | ETHUSD | H4 | 10Y | 7 | -5.2 | -0.747 ±0.523 | 0.103 | 5.8 | n<100 ! |
| keltner_d1_trend@v6 | -no_opex_day | USDJPY | H4 | 5Y | 7 | -0.7 | -0.098 ±0.389 | 0.659 | 1.9 | n<100 |
| keltner_d1_trend@v6 | -no_opex_day | USDJPY | H4 | 10Y | 11 | -3.1 | -0.284 ±0.275 | 0.299 | 3.1 | n<100 |

Data warnings:
- keltner_d1_trend@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|+no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|+no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|-no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|-no_holiday_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|+no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|+no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|-no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|-no_opex_day|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
