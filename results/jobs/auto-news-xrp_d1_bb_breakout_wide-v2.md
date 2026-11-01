# JOB auto-news-xrp_d1_bb_breakout_wide-v2 | filter | xrp_d1_bb_breakout_wide@v2 | 2026-11-01 08:39 UTC | 50 runs in 69s
Q: Does xrp_d1_bb_breakout_wide@v2 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | 5Y | 160 | +126.3 | +0.789 ±0.852 | +1.51 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | base | 10Y | 249 | +169.0 | +0.679 ±0.596 | +1.83 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | 5Y | 157 | +130.1 | +0.829 ±0.868 | +1.55 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | 10Y | 244 | +159.0 | +0.652 ±0.600 | +1.74 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | 5Y | 3 | -3.8 | -1.275 | -1.69 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | 10Y | 7 | +6.8 | +0.975 ±3.936 | +0.43 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | 5Y | 157 | +114.0 | +0.726 ±0.857 | +1.38 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | 10Y | 243 | +160.2 | +0.659 ±0.604 | +1.75 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | 5Y | 5 | +17.6 | +3.513 | +1.15 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | 10Y | 10 | +12.0 | +1.198 ±2.608 | +0.77 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | BTCUSD | H4 | 5Y | 41 | +28.3 | +0.690 ±0.771 | 2.26 | 7.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | BTCUSD | H4 | 10Y | 70 | +43.8 | +0.625 ±0.609 | 1.959 | 12.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | ETHUSD | H4 | 5Y | 40 | +16.1 | +0.402 ±0.845 | 1.575 | 7.9 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | ETHUSD | H4 | 10Y | 72 | +21.4 | +0.297 ±0.566 | 1.377 | 11.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XRPUSD | H4 | 5Y | 40 | +68.2 | +1.705 ±3.133 | 3.203 | 15.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | XRPUSD | H4 | 10Y | 68 | +90.1 | +1.325 ±1.958 | 2.53 | 20.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | SOLUSD | H4 | 5Y | 28 | +12.3 | +0.440 ±1.019 | 1.707 | 6.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | SOLUSD | H4 | 10Y | 28 | +12.3 | +0.440 ±1.019 | 1.707 | 6.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XMRUSD | H4 | 5Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XMRUSD | H4 | 10Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | BTCUSD | H4 | 5Y | 40 | +29.3 | +0.733 ±0.787 | 2.368 | 6.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | BTCUSD | H4 | 10Y | 69 | +44.8 | +0.649 ±0.617 | 2.004 | 12.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | ETHUSD | H4 | 5Y | 40 | +16.1 | +0.402 ±0.845 | 1.575 | 7.9 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | ETHUSD | H4 | 10Y | 72 | +21.4 | +0.297 ±0.566 | 1.377 | 11.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | XRPUSD | H4 | 5Y | 38 | +71.0 | +1.868 ±3.295 | 3.522 | 12.2 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | XRPUSD | H4 | 10Y | 64 | +79.1 | +1.236 ±2.046 | 2.449 | 18.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | SOLUSD | H4 | 5Y | 28 | +12.3 | +0.440 ±1.019 | 1.707 | 6.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | SOLUSD | H4 | 10Y | 28 | +12.3 | +0.440 ±1.019 | 1.707 | 6.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | XMRUSD | H4 | 5Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_holiday_day | XMRUSD | H4 | 10Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | BTCUSD | H4 | 5Y | 1 | -1.0 | -1.020 | 0.0 | 1.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | BTCUSD | H4 | 10Y | 2 | -3.1 | -1.567 ±0.899 | 0.0 | 3.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | ETHUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | ETHUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | XRPUSD | H4 | 5Y | 2 | -2.8 | -1.402 ±0.496 | 0.0 | 2.8 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | XRPUSD | H4 | 10Y | 5 | +10.0 | +1.992 ±5.478 | 2.864 | 2.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | SOLUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | SOLUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_holiday_day | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | BTCUSD | H4 | 5Y | 40 | +29.3 | +0.733 ±0.787 | 2.367 | 7.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | BTCUSD | H4 | 10Y | 68 | +46.0 | +0.677 ±0.624 | 2.06 | 11.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | ETHUSD | H4 | 5Y | 39 | +15.9 | +0.408 ±0.867 | 1.568 | 7.9 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | ETHUSD | H4 | 10Y | 70 | +22.4 | +0.321 ±0.581 | 1.403 | 10.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | XRPUSD | H4 | 5Y | 40 | +63.1 | +1.578 ±3.134 | 2.97 | 20.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | XRPUSD | H4 | 10Y | 67 | +86.1 | +1.285 ±1.986 | 2.461 | 20.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | SOLUSD | H4 | 5Y | 27 | +4.3 | +0.160 ±0.675 | 1.252 | 6.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | SOLUSD | H4 | 10Y | 27 | +4.3 | +0.160 ±0.675 | 1.252 | 6.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | XMRUSD | H4 | 5Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +no_opex_day | XMRUSD | H4 | 10Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | BTCUSD | H4 | 5Y | 1 | -1.0 | -1.010 | 0.0 | 1.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | BTCUSD | H4 | 10Y | 3 | -3.3 | -1.086 ±0.127 | 0.0 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | ETHUSD | H4 | 5Y | 1 | +0.2 | +0.179 | - | 0.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | ETHUSD | H4 | 10Y | 3 | -2.1 | -0.700 ±0.725 | 0.079 | 2.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | XRPUSD | H4 | 5Y | 1 | +4.0 | +3.991 | - | 0.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | XRPUSD | H4 | 10Y | 2 | +2.9 | +1.466 ±4.154 | 3.765 | 1.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | SOLUSD | H4 | 5Y | 2 | +14.4 | +7.203 ±12.397 | 44.173 | 0.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | SOLUSD | H4 | 10Y | 2 | +14.4 | +7.203 ±12.397 | 44.173 | 0.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -no_opex_day | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v2|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|base|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+no_holiday_day|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-no_holiday_day|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+no_opex_day|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-no_opex_day|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
