# JOB auto-news-supertrend_ema200_trend-v13 | filter | supertrend_ema200_trend@v13 | 2026-10-27 15:23 UTC | 40 runs in 351s
Q: Does supertrend_ema200_trend@v13 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | 5Y | 555 | +139.3 | +0.251 ±0.108 | +3.65 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v13 | +no_holiday_day | 5Y | 543 | +142.5 | +0.263 ±0.110 | +3.74 | screen ✓ |
| supertrend_ema200_trend@v13 | +no_holiday_day | 10Y | 798 | +223.7 | +0.280 ±0.107 | +4.01 | screen ✓ |
| supertrend_ema200_trend@v13 | -no_holiday_day | 5Y | 16 | -4.2 | -0.265 | -1.64 | n<100 |
| supertrend_ema200_trend@v13 | -no_holiday_day | 10Y | 21 | -4.2 | -0.200 | -1.41 | n<100 |
| supertrend_ema200_trend@v13 | +no_opex_day | 5Y | 537 | +132.1 | +0.246 ±0.111 | +3.50 | screen ✓ |
| supertrend_ema200_trend@v13 | +no_opex_day | 10Y | 789 | +200.0 | +0.254 ±0.105 | +3.72 | screen ✓ |
| supertrend_ema200_trend@v13 | -no_opex_day | 5Y | 18 | +7.2 | +0.397 | +1.42 | n<100 |
| supertrend_ema200_trend@v13 | -no_opex_day | 10Y | 26 | +20.5 | +0.787 ±0.892 | +1.42 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 5Y | 221 | +47.8 | +0.216 ±0.182 | 1.557 | 7.9 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 5Y | 104 | +20.6 | +0.198 ±0.274 | 1.521 | 8.5 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v13 | +no_holiday_day | BTCUSD | H1 | 5Y | 215 | +50.3 | +0.234 ±0.187 | 1.605 | 6.5 |  |
| supertrend_ema200_trend@v13 | +no_holiday_day | BTCUSD | H1 | 10Y | 319 | +72.4 | +0.227 ±0.184 | 1.507 | 18.2 | ! |
| supertrend_ema200_trend@v13 | +no_holiday_day | BTCUSD | H4 | 5Y | 101 | +21.9 | +0.217 ±0.281 | 1.576 | 8.5 |  |
| supertrend_ema200_trend@v13 | +no_holiday_day | BTCUSD | H4 | 10Y | 148 | +48.3 | +0.326 ±0.290 | 1.787 | 8.5 | ! |
| supertrend_ema200_trend@v13 | +no_holiday_day | XAUUSD | H1 | 5Y | 150 | +39.2 | +0.262 ±0.174 | 1.702 | 4.9 |  |
| supertrend_ema200_trend@v13 | +no_holiday_day | XAUUSD | H1 | 10Y | 217 | +55.6 | +0.256 ±0.146 | 1.706 | 6.3 |  |
| supertrend_ema200_trend@v13 | +no_holiday_day | XAUUSD | H4 | 5Y | 77 | +31.1 | +0.404 ±0.293 | 2.304 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +no_holiday_day | XAUUSD | H4 | 10Y | 114 | +47.4 | +0.416 ±0.287 | 2.303 | 5.7 |  |
| supertrend_ema200_trend@v13 | -no_holiday_day | BTCUSD | H1 | 5Y | 7 | -2.8 | -0.402 ±0.262 | 0.067 | 3.0 | n<100 |
| supertrend_ema200_trend@v13 | -no_holiday_day | BTCUSD | H1 | 10Y | 9 | -1.5 | -0.164 ±0.356 | 0.512 | 3.0 | n<100 ! |
| supertrend_ema200_trend@v13 | -no_holiday_day | BTCUSD | H4 | 5Y | 3 | -1.3 | -0.447 ±0.417 | 0.042 | 1.4 | n<100 |
| supertrend_ema200_trend@v13 | -no_holiday_day | BTCUSD | H4 | 10Y | 5 | -1.8 | -0.362 ±0.244 | 0.032 | 1.8 | n<100 ! |
| supertrend_ema200_trend@v13 | -no_holiday_day | XAUUSD | H1 | 5Y | 5 | -1.0 | -0.206 ±0.314 | 0.317 | 1.4 | n<100 |
| supertrend_ema200_trend@v13 | -no_holiday_day | XAUUSD | H1 | 10Y | 6 | -1.9 | -0.309 ±0.308 | 0.205 | 2.2 | n<100 |
| supertrend_ema200_trend@v13 | -no_holiday_day | XAUUSD | H4 | 5Y | 1 | +0.9 | +0.950 | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -no_holiday_day | XAUUSD | H4 | 10Y | 1 | +0.9 | +0.950 | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | +no_opex_day | BTCUSD | H1 | 5Y | 214 | +45.7 | +0.214 ±0.188 | 1.54 | 7.9 |  |
| supertrend_ema200_trend@v13 | +no_opex_day | BTCUSD | H1 | 10Y | 317 | +54.7 | +0.173 ±0.172 | 1.38 | 18.2 | ! |
| supertrend_ema200_trend@v13 | +no_opex_day | BTCUSD | H4 | 5Y | 103 | +21.4 | +0.208 ±0.276 | 1.551 | 8.5 |  |
| supertrend_ema200_trend@v13 | +no_opex_day | BTCUSD | H4 | 10Y | 151 | +48.4 | +0.320 ±0.284 | 1.789 | 8.5 | ! |
| supertrend_ema200_trend@v13 | +no_opex_day | XAUUSD | H1 | 5Y | 145 | +34.0 | +0.235 ±0.173 | 1.634 | 4.9 |  |
| supertrend_ema200_trend@v13 | +no_opex_day | XAUUSD | H1 | 10Y | 211 | +50.1 | +0.238 ±0.147 | 1.654 | 6.3 |  |
| supertrend_ema200_trend@v13 | +no_opex_day | XAUUSD | H4 | 5Y | 75 | +31.0 | +0.413 ±0.301 | 2.312 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +no_opex_day | XAUUSD | H4 | 10Y | 110 | +46.8 | +0.425 ±0.297 | 2.31 | 5.7 |  |
| supertrend_ema200_trend@v13 | -no_opex_day | BTCUSD | H1 | 5Y | 7 | +2.0 | +0.289 ±0.454 | 2.854 | 1.1 | n<100 |
| supertrend_ema200_trend@v13 | -no_opex_day | BTCUSD | H1 | 10Y | 10 | +16.5 | +1.654 ±2.161 | 10.187 | 1.1 | n<100 ! |
| supertrend_ema200_trend@v13 | -no_opex_day | BTCUSD | H4 | 5Y | 1 | -0.8 | -0.766 | 0.0 | 0.8 | n<100 |
| supertrend_ema200_trend@v13 | -no_opex_day | BTCUSD | H4 | 10Y | 2 | -1.9 | -0.965 ±0.326 | 0.0 | 1.9 | n<100 ! |
| supertrend_ema200_trend@v13 | -no_opex_day | XAUUSD | H1 | 5Y | 7 | +4.8 | +0.689 ±1.042 | 2.934 | 1.5 | n<100 |
| supertrend_ema200_trend@v13 | -no_opex_day | XAUUSD | H1 | 10Y | 9 | +4.3 | +0.475 ±0.838 | 2.327 | 1.5 | n<100 |
| supertrend_ema200_trend@v13 | -no_opex_day | XAUUSD | H4 | 5Y | 3 | +1.1 | +0.359 ±0.501 | 5.569 | 0.2 | n<100 |
| supertrend_ema200_trend@v13 | -no_opex_day | XAUUSD | H4 | 10Y | 5 | +1.6 | +0.316 ±0.450 | 3.372 | 0.4 | n<100 |

Data warnings:
- supertrend_ema200_trend@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+no_holiday_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-no_holiday_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-no_holiday_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+no_opex_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-no_opex_day|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-no_opex_day|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
