# JOB auto-news-keltner_d1_trend-v8 | filter | keltner_d1_trend@v8 | 2026-11-02 09:01 UTC | 80 runs in 170s
Q: Does keltner_d1_trend@v8 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | 5Y | 338 | +216.6 | +0.641 ±0.357 | +2.75 | screen ✓ |
| keltner_d1_trend@v8 | base | 10Y | 651 | +214.2 | +0.329 ±0.223 | +2.29 | screen ✓ |
| keltner_d1_trend@v8 | +no_holiday_day | 5Y | 336 | +218.7 | +0.651 ±0.359 | +2.78 | screen ✓ |
| keltner_d1_trend@v8 | +no_holiday_day | 10Y | 646 | +217.6 | +0.337 ±0.224 | +2.34 | screen ✓ |
| keltner_d1_trend@v8 | -no_holiday_day | 5Y | 14 | +29.7 | +2.119 | +0.80 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | 10Y | 35 | +10.8 | +0.308 ±1.804 | +0.28 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | 5Y | 334 | +218.9 | +0.655 ±0.361 | +2.84 | screen ✓ |
| keltner_d1_trend@v8 | +no_opex_day | 10Y | 648 | +213.5 | +0.329 ±0.223 | +2.32 | screen ✓ |
| keltner_d1_trend@v8 | -no_opex_day | 5Y | 44 | +18.4 | +0.419 ±0.862 | +0.81 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | 10Y | 87 | +13.8 | +0.159 ±0.538 | +0.49 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 5Y | 45 | +53.2 | +1.181 ±1.187 | 2.715 | 9.1 | n<100 |
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 10Y | 74 | +92.4 | +1.249 ±0.920 | 2.748 | 9.1 | n<100 ! |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 5Y | 44 | +33.1 | +0.752 ±0.967 | 2.035 | 8.6 | n<100 |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 10Y | 81 | +41.5 | +0.512 ±0.630 | 1.691 | 11.7 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 5Y | 40 | +18.4 | +0.461 ±0.686 | 1.738 | 6.0 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 10Y | 90 | -3.9 | -0.043 ±0.355 | 0.941 | 25.9 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 5Y | 37 | +5.5 | +0.148 ±0.668 | 1.204 | 7.3 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 10Y | 80 | -10.5 | -0.132 ±0.367 | 0.831 | 25.3 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 5Y | 35 | +14.1 | +0.404 ±0.662 | 1.668 | 7.2 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 10Y | 82 | -4.3 | -0.053 ±0.394 | 0.929 | 26.4 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 5Y | 44 | +30.8 | +0.700 ±1.504 | 1.874 | 20.9 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 10Y | 85 | +26.5 | +0.311 ±0.857 | 1.372 | 30.9 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 5Y | 48 | +28.5 | +0.594 ±0.803 | 1.78 | 8.4 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 10Y | 82 | +35.1 | +0.428 ±0.579 | 1.496 | 18.7 | n<100 ! |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 5Y | 45 | +32.9 | +0.732 ±1.083 | 2.168 | 7.5 | n<100 |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 10Y | 77 | +37.6 | +0.488 ±0.737 | 1.731 | 17.0 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | BTCUSD | H4 | 5Y | 44 | +54.2 | +1.231 ±1.211 | 2.808 | 9.1 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | BTCUSD | H4 | 10Y | 72 | +97.0 | +1.347 ±0.938 | 3.01 | 9.1 | n<100 ! |
| keltner_d1_trend@v8 | +no_holiday_day | XAUUSD | H4 | 5Y | 44 | +33.1 | +0.752 ±0.967 | 2.035 | 8.6 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | XAUUSD | H4 | 10Y | 81 | +41.5 | +0.512 ±0.630 | 1.691 | 11.7 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | NAS100 | H4 | 5Y | 40 | +18.4 | +0.461 ±0.686 | 1.739 | 6.0 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | NAS100 | H4 | 10Y | 90 | -3.9 | -0.043 ±0.355 | 0.941 | 25.9 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | GER40 | H4 | 5Y | 36 | +6.6 | +0.183 ±0.684 | 1.256 | 6.2 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | GER40 | H4 | 10Y | 79 | -9.9 | -0.125 ±0.370 | 0.838 | 24.6 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | US500 | H4 | 5Y | 35 | +14.1 | +0.404 ±0.662 | 1.668 | 7.2 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | US500 | H4 | 10Y | 82 | -4.3 | -0.053 ±0.394 | 0.929 | 26.4 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | XAGUSD | H4 | 5Y | 44 | +30.8 | +0.700 ±1.504 | 1.874 | 20.9 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | XAGUSD | H4 | 10Y | 85 | +26.5 | +0.311 ±0.857 | 1.372 | 30.9 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | ETHUSD | H4 | 5Y | 48 | +28.5 | +0.594 ±0.803 | 1.78 | 8.4 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | ETHUSD | H4 | 10Y | 81 | +32.2 | +0.398 ±0.584 | 1.455 | 18.7 | n<100 ! |
| keltner_d1_trend@v8 | +no_holiday_day | USDJPY | H4 | 5Y | 45 | +32.9 | +0.732 ±1.083 | 2.168 | 7.5 | n<100 |
| keltner_d1_trend@v8 | +no_holiday_day | USDJPY | H4 | 10Y | 76 | +38.6 | +0.508 ±0.746 | 1.766 | 17.0 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | BTCUSD | H4 | 5Y | 4 | -4.1 | -1.032 ±0.021 | 0.0 | 4.1 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | BTCUSD | H4 | 10Y | 7 | -10.3 | -1.471 ±0.583 | 0.0 | 10.3 | n<100 ! |
| keltner_d1_trend@v8 | -no_holiday_day | XAUUSD | H4 | 5Y | 2 | +4.5 | +2.265 ±5.657 | 4.856 | 1.2 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | XAUUSD | H4 | 10Y | 3 | +3.5 | +1.161 ±3.737 | 2.567 | 2.2 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | NAS100 | H4 | 5Y | 1 | -1.0 | -1.037 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | NAS100 | H4 | 10Y | 3 | -3.3 | -1.091 ±0.090 | 0.0 | 3.3 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | GER40 | H4 | 5Y | 1 | -1.1 | -1.120 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | GER40 | H4 | 10Y | 4 | -2.1 | -0.514 ±1.176 | 0.439 | 2.5 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | US500 | H4 | 5Y | 2 | -2.1 | -1.035 ±0.012 | 0.0 | 2.1 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | US500 | H4 | 10Y | 6 | -5.6 | -0.928 ±0.251 | 0.0 | 5.6 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | XAGUSD | H4 | 5Y | 2 | +35.5 | +17.769 ±31.023 | 33.574 | 1.1 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | XAGUSD | H4 | 10Y | 3 | +34.2 | +11.416 ±20.737 | 15.371 | 2.4 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | ETHUSD | H4 | 5Y | 1 | -1.0 | -1.042 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | ETHUSD | H4 | 10Y | 5 | -1.7 | -0.335 ±1.313 | 0.63 | 4.5 | n<100 ! |
| keltner_d1_trend@v8 | -no_holiday_day | USDJPY | H4 | 5Y | 1 | -1.0 | -1.012 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v8 | -no_holiday_day | USDJPY | H4 | 10Y | 4 | -4.1 | -1.020 ±0.009 | 0.0 | 4.1 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | BTCUSD | H4 | 5Y | 44 | +54.2 | +1.231 ±1.211 | 2.807 | 9.1 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | BTCUSD | H4 | 10Y | 73 | +93.4 | +1.280 ±0.931 | 2.802 | 9.1 | n<100 ! |
| keltner_d1_trend@v8 | +no_opex_day | XAUUSD | H4 | 5Y | 45 | +31.9 | +0.709 ±0.948 | 1.962 | 9.8 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | XAUUSD | H4 | 10Y | 82 | +40.5 | +0.494 ±0.623 | 1.665 | 11.7 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | NAS100 | H4 | 5Y | 41 | +16.1 | +0.393 ±0.673 | 1.607 | 6.2 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | NAS100 | H4 | 10Y | 90 | -4.5 | -0.050 ±0.354 | 0.931 | 24.3 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | GER40 | H4 | 5Y | 35 | +7.7 | +0.219 ±0.701 | 1.311 | 7.3 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | GER40 | H4 | 10Y | 79 | -9.1 | -0.115 ±0.370 | 0.85 | 26.0 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | US500 | H4 | 5Y | 33 | +15.0 | +0.455 ±0.655 | 1.799 | 6.1 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | US500 | H4 | 10Y | 80 | -3.4 | -0.042 ±0.391 | 0.943 | 25.2 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | XAGUSD | H4 | 5Y | 43 | +32.3 | +0.751 ±1.541 | 1.931 | 19.4 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | XAGUSD | H4 | 10Y | 84 | +25.6 | +0.304 ±0.867 | 1.363 | 31.8 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | ETHUSD | H4 | 5Y | 48 | +28.8 | +0.600 ±0.802 | 1.793 | 8.4 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | ETHUSD | H4 | 10Y | 81 | +36.6 | +0.451 ±0.584 | 1.527 | 17.5 | n<100 ! |
| keltner_d1_trend@v8 | +no_opex_day | USDJPY | H4 | 5Y | 45 | +32.9 | +0.732 ±1.083 | 2.168 | 7.5 | n<100 |
| keltner_d1_trend@v8 | +no_opex_day | USDJPY | H4 | 10Y | 79 | +34.4 | +0.435 ±0.720 | 1.631 | 17.9 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | BTCUSD | H4 | 5Y | 7 | +12.0 | +1.721 ±4.352 | 3.137 | 4.3 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | BTCUSD | H4 | 10Y | 8 | +11.0 | +1.379 ±3.811 | 2.657 | 4.3 | n<100 ! |
| keltner_d1_trend@v8 | -no_opex_day | XAUUSD | H4 | 5Y | 6 | +3.4 | +0.570 ±1.735 | 2.128 | 1.9 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | XAUUSD | H4 | 10Y | 16 | -8.5 | -0.529 ±0.714 | 0.432 | 13.8 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | NAS100 | H4 | 5Y | 2 | -0.2 | -0.090 ±1.502 | 0.821 | 1.0 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | NAS100 | H4 | 10Y | 10 | -1.1 | -0.109 ±0.987 | 0.869 | 4.8 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | GER40 | H4 | 5Y | 6 | -4.4 | -0.726 ±0.576 | 0.19 | 5.4 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | GER40 | H4 | 10Y | 14 | -5.6 | -0.399 ±0.653 | 0.539 | 9.2 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | US500 | H4 | 5Y | 5 | +4.0 | +0.797 ±2.969 | 1.99 | 2.2 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | US500 | H4 | 10Y | 10 | +8.0 | +0.805 ±1.702 | 2.171 | 5.1 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | XAGUSD | H4 | 5Y | 5 | +7.9 | +1.587 ±2.897 | 4.124 | 2.5 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | XAGUSD | H4 | 10Y | 10 | +19.1 | +1.907 ±2.452 | 4.121 | 3.6 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | ETHUSD | H4 | 5Y | 6 | -2.3 | -0.376 ±1.191 | 0.59 | 4.5 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | ETHUSD | H4 | 10Y | 8 | -5.5 | -0.691 ±0.945 | 0.37 | 7.7 | n<100 ! |
| keltner_d1_trend@v8 | -no_opex_day | USDJPY | H4 | 5Y | 7 | -2.2 | -0.308 ±0.760 | 0.574 | 4.1 | n<100 |
| keltner_d1_trend@v8 | -no_opex_day | USDJPY | H4 | 10Y | 11 | -3.7 | -0.333 ±0.511 | 0.484 | 4.1 | n<100 |

Data warnings:
- keltner_d1_trend@v8|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|+no_holiday_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|+no_holiday_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|-no_holiday_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|-no_holiday_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|+no_opex_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|+no_opex_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|-no_opex_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|-no_opex_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
