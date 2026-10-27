# JOB auto-news-keltner_breakout-v12 | filter | keltner_breakout@v12 | 2026-10-27 15:13 UTC | 100 runs in 646s
Q: Does keltner_breakout@v12 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | 5Y | 938 | +190.4 | +0.203 ±0.094 | +3.28 | screen ✓ |
| keltner_breakout@v12 | base | 10Y | 1620 | +252.5 | +0.156 ±0.069 | +3.31 | screen ✓ |
| keltner_breakout@v12 | +no_holiday_day | 5Y | 927 | +197.8 | +0.213 ±0.095 | +3.41 | screen ✓ |
| keltner_breakout@v12 | +no_holiday_day | 10Y | 1606 | +261.7 | +0.163 ±0.070 | +3.44 | screen ✓ |
| keltner_breakout@v12 | -no_holiday_day | 5Y | 14 | -10.1 | -0.720 | -2.36 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | 10Y | 23 | -13.8 | -0.600 | -2.47 | n<100 |
| keltner_breakout@v12 | +no_opex_day | 5Y | 902 | +181.2 | +0.201 ±0.097 | +3.16 | screen ✓ |
| keltner_breakout@v12 | +no_opex_day | 10Y | 1571 | +235.8 | +0.150 ±0.071 | +3.12 | screen ✓ |
| keltner_breakout@v12 | -no_opex_day | 5Y | 50 | +9.0 | +0.181 | +0.99 | n<100 |
| keltner_breakout@v12 | -no_opex_day | 10Y | 72 | +16.4 | +0.228 ±0.226 | +1.49 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v12 | base | BTCUSD | H1 | 5Y | 118 | +41.8 | +0.354 ±0.361 | 1.665 | 9.7 |  |
| keltner_breakout@v12 | base | BTCUSD | H1 | 10Y | 174 | +63.3 | +0.364 ±0.293 | 1.686 | 11.1 | ! |
| keltner_breakout@v12 | base | BTCUSD | H4 | 5Y | 47 | +42.1 | +0.896 ±0.578 | 2.952 | 4.5 | n<100 |
| keltner_breakout@v12 | base | BTCUSD | H4 | 10Y | 80 | +60.8 | +0.759 ±0.426 | 2.605 | 4.5 | n<100 ! |
| keltner_breakout@v12 | base | XAUUSD | H1 | 5Y | 177 | +17.6 | +0.099 ±0.179 | 1.197 | 26.1 |  |
| keltner_breakout@v12 | base | XAUUSD | H1 | 10Y | 261 | +30.6 | +0.117 ±0.160 | 1.225 | 26.1 |  |
| keltner_breakout@v12 | base | XAUUSD | H4 | 5Y | 85 | +4.9 | +0.058 ±0.216 | 1.142 | 10.3 | n<100 |
| keltner_breakout@v12 | base | XAUUSD | H4 | 10Y | 118 | +17.5 | +0.148 ±0.219 | 1.345 | 10.3 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 5Y | 178 | +24.8 | +0.139 ±0.216 | 1.259 | 13.8 |  |
| keltner_breakout@v12 | base | NAS100 | H1 | 10Y | 358 | +38.6 | +0.108 ±0.140 | 1.207 | 16.3 |  |
| keltner_breakout@v12 | base | NAS100 | H4 | 5Y | 71 | +11.5 | +0.162 ±0.240 | 1.407 | 7.8 | n<100 |
| keltner_breakout@v12 | base | NAS100 | H4 | 10Y | 135 | +15.9 | +0.118 ±0.168 | 1.286 | 7.8 |  |
| keltner_breakout@v12 | base | XTIUSD | H1 | 5Y | 50 | +7.8 | +0.155 ±0.331 | 1.368 | 6.8 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H1 | 10Y | 131 | -13.4 | -0.102 ±0.183 | 0.807 | 25.3 | ! |
| keltner_breakout@v12 | base | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v12 | base | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v12 | base | GER40 | H1 | 5Y | 137 | +25.6 | +0.187 ±0.251 | 1.379 | 12.3 |  |
| keltner_breakout@v12 | base | GER40 | H1 | 10Y | 227 | +28.0 | +0.123 ±0.189 | 1.229 | 18.5 |  |
| keltner_breakout@v12 | base | GER40 | H4 | 5Y | 57 | +5.0 | +0.088 ±0.319 | 1.17 | 6.0 | n<100 |
| keltner_breakout@v12 | base | GER40 | H4 | 10Y | 85 | +13.7 | +0.162 ±0.259 | 1.336 | 10.3 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | BTCUSD | H1 | 5Y | 115 | +42.6 | +0.370 ±0.369 | 1.7 | 8.9 |  |
| keltner_breakout@v12 | +no_holiday_day | BTCUSD | H1 | 10Y | 171 | +64.1 | +0.375 ±0.298 | 1.711 | 11.1 | ! |
| keltner_breakout@v12 | +no_holiday_day | BTCUSD | H4 | 5Y | 46 | +43.1 | +0.938 ±0.587 | 3.101 | 4.5 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | BTCUSD | H4 | 10Y | 79 | +61.8 | +0.782 ±0.430 | 2.679 | 4.5 | n<100 ! |
| keltner_breakout@v12 | +no_holiday_day | XAUUSD | H1 | 5Y | 175 | +19.7 | +0.113 ±0.181 | 1.227 | 25.1 |  |
| keltner_breakout@v12 | +no_holiday_day | XAUUSD | H1 | 10Y | 257 | +33.9 | +0.132 ±0.161 | 1.257 | 25.1 |  |
| keltner_breakout@v12 | +no_holiday_day | XAUUSD | H4 | 5Y | 85 | +4.9 | +0.058 ±0.216 | 1.142 | 10.3 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | XAUUSD | H4 | 10Y | 118 | +17.5 | +0.148 ±0.219 | 1.345 | 10.3 |  |
| keltner_breakout@v12 | +no_holiday_day | NAS100 | H1 | 5Y | 177 | +25.8 | +0.146 ±0.217 | 1.272 | 13.8 |  |
| keltner_breakout@v12 | +no_holiday_day | NAS100 | H1 | 10Y | 356 | +40.6 | +0.114 ±0.141 | 1.221 | 16.3 |  |
| keltner_breakout@v12 | +no_holiday_day | NAS100 | H4 | 5Y | 71 | +11.5 | +0.162 ±0.240 | 1.407 | 7.8 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | NAS100 | H4 | 10Y | 135 | +15.9 | +0.118 ±0.168 | 1.286 | 7.8 |  |
| keltner_breakout@v12 | +no_holiday_day | XTIUSD | H1 | 5Y | 49 | +8.8 | +0.179 ±0.335 | 1.438 | 6.8 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | XTIUSD | H1 | 10Y | 130 | -12.8 | -0.098 ±0.184 | 0.815 | 25.4 | ! |
| keltner_breakout@v12 | +no_holiday_day | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v12 | +no_holiday_day | GER40 | H1 | 5Y | 134 | +26.9 | +0.201 ±0.255 | 1.412 | 12.3 |  |
| keltner_breakout@v12 | +no_holiday_day | GER40 | H1 | 10Y | 224 | +29.3 | +0.131 ±0.191 | 1.244 | 18.5 |  |
| keltner_breakout@v12 | +no_holiday_day | GER40 | H4 | 5Y | 57 | +5.1 | +0.089 ±0.319 | 1.171 | 6.0 | n<100 |
| keltner_breakout@v12 | +no_holiday_day | GER40 | H4 | 10Y | 85 | +13.8 | +0.162 ±0.259 | 1.336 | 10.3 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | BTCUSD | H1 | 5Y | 3 | -0.8 | -0.267 ±1.222 | 0.603 | 2.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | BTCUSD | H1 | 10Y | 3 | -0.8 | -0.267 ±1.222 | 0.603 | 2.0 | n<100 ! |
| keltner_breakout@v12 | -no_holiday_day | BTCUSD | H4 | 5Y | 1 | -1.0 | -1.041 | 0.0 | 1.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | BTCUSD | H4 | 10Y | 2 | -2.2 | -1.118 ±0.128 | 0.0 | 2.2 | n<100 ! |
| keltner_breakout@v12 | -no_holiday_day | XAUUSD | H1 | 5Y | 3 | -3.2 | -1.051 ±0.055 | 0.0 | 3.2 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | XAUUSD | H1 | 10Y | 7 | -1.9 | -0.273 ±0.827 | 0.636 | 4.2 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | NAS100 | H1 | 5Y | 1 | -1.0 | -1.010 | 0.0 | 1.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | NAS100 | H1 | 10Y | 2 | -2.0 | -1.010 ±0.000 | 0.0 | 2.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | XTIUSD | H1 | 5Y | 1 | -1.0 | -1.020 | 0.0 | 1.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | XTIUSD | H1 | 10Y | 4 | -3.8 | -0.940 ±0.148 | 0.0 | 3.8 | n<100 ! |
| keltner_breakout@v12 | -no_holiday_day | XTIUSD | H4 | 5Y | 1 | -0.7 | -0.656 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | XTIUSD | H4 | 10Y | 1 | -0.7 | -0.656 | 0.0 | 0.7 | n<100 ! |
| keltner_breakout@v12 | -no_holiday_day | GER40 | H1 | 5Y | 3 | -1.4 | -0.453 ±0.973 | 0.349 | 2.1 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | GER40 | H1 | 10Y | 3 | -1.4 | -0.453 ±0.973 | 0.349 | 2.1 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | GER40 | H4 | 5Y | 1 | -1.0 | -1.045 | 0.0 | 1.0 | n<100 |
| keltner_breakout@v12 | -no_holiday_day | GER40 | H4 | 10Y | 1 | -1.0 | -1.045 | 0.0 | 1.0 | n<100 |
| keltner_breakout@v12 | +no_opex_day | BTCUSD | H1 | 5Y | 113 | +37.9 | +0.335 ±0.374 | 1.621 | 10.8 |  |
| keltner_breakout@v12 | +no_opex_day | BTCUSD | H1 | 10Y | 167 | +57.7 | +0.345 ±0.304 | 1.639 | 12.8 | ! |
| keltner_breakout@v12 | +no_opex_day | BTCUSD | H4 | 5Y | 43 | +42.7 | +0.992 ±0.625 | 3.114 | 3.6 | n<100 |
| keltner_breakout@v12 | +no_opex_day | BTCUSD | H4 | 10Y | 74 | +56.7 | +0.766 ±0.454 | 2.555 | 4.4 | n<100 ! |
| keltner_breakout@v12 | +no_opex_day | XAUUSD | H1 | 5Y | 173 | +13.0 | +0.075 ±0.181 | 1.147 | 29.0 |  |
| keltner_breakout@v12 | +no_opex_day | XAUUSD | H1 | 10Y | 257 | +26.1 | +0.101 ±0.161 | 1.192 | 29.0 |  |
| keltner_breakout@v12 | +no_opex_day | XAUUSD | H4 | 5Y | 80 | +4.2 | +0.053 ±0.229 | 1.125 | 11.0 | n<100 |
| keltner_breakout@v12 | +no_opex_day | XAUUSD | H4 | 10Y | 112 | +17.1 | +0.152 ±0.230 | 1.343 | 11.0 |  |
| keltner_breakout@v12 | +no_opex_day | NAS100 | H1 | 5Y | 175 | +25.1 | +0.143 ±0.220 | 1.265 | 12.9 |  |
| keltner_breakout@v12 | +no_opex_day | NAS100 | H1 | 10Y | 352 | +38.4 | +0.109 ±0.142 | 1.209 | 15.3 |  |
| keltner_breakout@v12 | +no_opex_day | NAS100 | H4 | 5Y | 69 | +9.8 | +0.142 ±0.246 | 1.346 | 7.8 | n<100 |
| keltner_breakout@v12 | +no_opex_day | NAS100 | H4 | 10Y | 132 | +13.9 | +0.106 ±0.172 | 1.25 | 7.8 |  |
| keltner_breakout@v12 | +no_opex_day | XTIUSD | H1 | 5Y | 49 | +8.2 | +0.167 ±0.337 | 1.395 | 6.8 | n<100 |
| keltner_breakout@v12 | +no_opex_day | XTIUSD | H1 | 10Y | 128 | -12.9 | -0.101 ±0.187 | 0.813 | 25.3 | ! |
| keltner_breakout@v12 | +no_opex_day | XTIUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±1.027 | 2.06 | 5.2 | n<100 |
| keltner_breakout@v12 | +no_opex_day | XTIUSD | H4 | 10Y | 51 | -2.4 | -0.048 ±0.407 | 0.918 | 17.0 | n<100 ! |
| keltner_breakout@v12 | +no_opex_day | GER40 | H1 | 5Y | 130 | +24.5 | +0.189 ±0.259 | 1.384 | 11.3 |  |
| keltner_breakout@v12 | +no_opex_day | GER40 | H1 | 10Y | 218 | +27.1 | +0.124 ±0.194 | 1.229 | 18.3 |  |
| keltner_breakout@v12 | +no_opex_day | GER40 | H4 | 5Y | 52 | +6.5 | +0.124 ±0.347 | 1.235 | 6.0 | n<100 |
| keltner_breakout@v12 | +no_opex_day | GER40 | H4 | 10Y | 80 | +14.3 | +0.178 ±0.274 | 1.36 | 9.7 | n<100 |
| keltner_breakout@v12 | -no_opex_day | BTCUSD | H1 | 5Y | 6 | +4.1 | +0.675 ±0.924 | 3.225 | 1.8 | n<100 |
| keltner_breakout@v12 | -no_opex_day | BTCUSD | H1 | 10Y | 8 | +5.7 | +0.715 ±0.727 | 4.115 | 1.8 | n<100 ! |
| keltner_breakout@v12 | -no_opex_day | BTCUSD | H4 | 5Y | 5 | -1.1 | -0.210 ±0.485 | 0.432 | 1.9 | n<100 |
| keltner_breakout@v12 | -no_opex_day | BTCUSD | H4 | 10Y | 8 | +4.0 | +0.496 ±0.815 | 3.14 | 1.9 | n<100 ! |
| keltner_breakout@v12 | -no_opex_day | XAUUSD | H1 | 5Y | 7 | +3.3 | +0.471 ±0.798 | 2.301 | 1.5 | n<100 |
| keltner_breakout@v12 | -no_opex_day | XAUUSD | H1 | 10Y | 8 | +6.3 | +0.789 ±0.866 | 3.489 | 1.5 | n<100 |
| keltner_breakout@v12 | -no_opex_day | XAUUSD | H4 | 5Y | 7 | -0.4 | -0.061 ±0.360 | 0.764 | 1.1 | n<100 |
| keltner_breakout@v12 | -no_opex_day | XAUUSD | H4 | 10Y | 9 | -0.9 | -0.097 ±0.278 | 0.612 | 1.6 | n<100 |
| keltner_breakout@v12 | -no_opex_day | NAS100 | H1 | 5Y | 4 | +3.0 | +0.743 ±1.503 | 3.962 | 1.0 | n<100 |
| keltner_breakout@v12 | -no_opex_day | NAS100 | H1 | 10Y | 11 | +0.8 | +0.073 ±0.761 | 1.131 | 2.5 | n<100 |
| keltner_breakout@v12 | -no_opex_day | NAS100 | H4 | 5Y | 4 | +2.0 | +0.501 ±0.367 | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_opex_day | NAS100 | H4 | 10Y | 6 | +2.7 | +0.445 ±0.241 | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_opex_day | XTIUSD | H1 | 5Y | 1 | -0.4 | -0.400 | 0.0 | 0.4 | n<100 |
| keltner_breakout@v12 | -no_opex_day | XTIUSD | H1 | 10Y | 3 | -0.5 | -0.161 ±0.261 | 0.224 | 0.6 | n<100 ! |
| keltner_breakout@v12 | -no_opex_day | XTIUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v12 | -no_opex_day | XTIUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_breakout@v12 | -no_opex_day | GER40 | H1 | 5Y | 10 | -0.2 | -0.023 ±0.759 | 0.96 | 3.5 | n<100 |
| keltner_breakout@v12 | -no_opex_day | GER40 | H1 | 10Y | 12 | -0.4 | -0.033 ±0.627 | 0.933 | 3.5 | n<100 |
| keltner_breakout@v12 | -no_opex_day | GER40 | H4 | 5Y | 6 | -1.2 | -0.194 ±0.405 | 0.462 | 1.9 | n<100 |
| keltner_breakout@v12 | -no_opex_day | GER40 | H4 | 10Y | 7 | -1.3 | -0.187 ±0.343 | 0.433 | 1.9 | n<100 |

Data warnings:
- keltner_breakout@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+no_holiday_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+no_holiday_day|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+no_holiday_day|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-no_holiday_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-no_holiday_day|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-no_holiday_day|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+no_opex_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|+no_opex_day|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|+no_opex_day|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-no_opex_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|-no_opex_day|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|-no_opex_day|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
