# JOB xrp-wide-v1-stop-sweep | sweep | xrp_d1_bb_breakout_wide@v1 | 2026-11-02 08:38 UTC | 60 runs in 77s
Q: Does a 2-3 daily-ATR stop narrow the crypto daily band breakout's interval without losing its score?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | 3Y | 113 | +32.7 | +0.289 ±0.337 | +1.41 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | 5Y | 157 | +35.5 | +0.226 ±0.249 | +1.48 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | 10Y | 241 | +56.9 | +0.236 ±0.195 | +1.95 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | 3Y | 114 | +55.6 | +0.488 ±0.638 | +1.25 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | 5Y | 159 | +57.7 | +0.363 ±0.471 | +1.26 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | 10Y | 244 | +99.4 | +0.407 ±0.365 | +1.79 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | 3Y | 114 | +43.7 | +0.383 ±0.521 | +1.20 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | 5Y | 158 | +46.5 | +0.294 ±0.386 | +1.24 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | 10Y | 242 | +81.6 | +0.337 ±0.301 | +1.80 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | 3Y | 113 | +39.2 | +0.346 ±0.442 | +1.28 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | 5Y | 157 | +42.9 | +0.273 ±0.327 | +1.37 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | 10Y | 241 | +72.4 | +0.300 ±0.255 | +1.90 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | BTCUSD | H4 | 3Y | 29 | +1.6 | +0.056 ±0.191 | 1.289 | 1.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | BTCUSD | H4 | 5Y | 41 | +4.9 | +0.120 ±0.209 | 1.607 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | BTCUSD | H4 | 10Y | 69 | +10.2 | +0.147 ±0.180 | 1.659 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | ETHUSD | H4 | 3Y | 28 | +1.7 | +0.062 ±0.289 | 1.268 | 2.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | ETHUSD | H4 | 5Y | 40 | +2.7 | +0.067 ±0.222 | 1.307 | 3.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | ETHUSD | H4 | 10Y | 71 | +2.0 | +0.028 ±0.159 | 1.106 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | XRPUSD | H4 | 3Y | 23 | +21.2 | +0.921 ±1.553 | 5.755 | 2.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | XRPUSD | H4 | 5Y | 37 | +22.2 | +0.600 ±0.970 | 4.091 | 3.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | XRPUSD | H4 | 10Y | 62 | +39.0 | +0.629 ±0.690 | 3.142 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | SOLUSD | H4 | 3Y | 22 | +8.1 | +0.369 ±0.394 | 4.598 | 0.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | SOLUSD | H4 | 5Y | 28 | +5.7 | +0.202 ±0.326 | 2.201 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | SOLUSD | H4 | 10Y | 28 | +5.7 | +0.202 ±0.326 | 2.201 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | XMRUSD | H4 | 3Y | 11 | +0.1 | +0.005 ±0.358 | 1.018 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | XMRUSD | H4 | 5Y | 11 | +0.1 | +0.005 ±0.358 | 1.018 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (sl_atr=4.0) | XMRUSD | H4 | 10Y | 11 | +0.1 | +0.005 ±0.358 | 1.018 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | BTCUSD | H4 | 3Y | 29 | +3.2 | +0.111 ±0.382 | 1.285 | 3.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | BTCUSD | H4 | 5Y | 41 | +9.7 | +0.237 ±0.414 | 1.606 | 4.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | BTCUSD | H4 | 10Y | 69 | +19.6 | +0.284 ±0.356 | 1.633 | 6.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | ETHUSD | H4 | 3Y | 28 | +2.9 | +0.103 ±0.578 | 1.216 | 5.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | ETHUSD | H4 | 5Y | 40 | +3.1 | +0.077 ±0.448 | 1.158 | 7.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | ETHUSD | H4 | 10Y | 71 | +3.4 | +0.049 ±0.310 | 1.092 | 8.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | XRPUSD | H4 | 3Y | 24 | +38.1 | +1.588 ±2.847 | 4.504 | 6.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | XRPUSD | H4 | 5Y | 39 | +37.8 | +0.968 ±1.763 | 3.114 | 10.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | XRPUSD | H4 | 10Y | 65 | +69.2 | +1.064 ±1.241 | 2.879 | 11.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | SOLUSD | H4 | 3Y | 22 | +11.7 | +0.530 ±0.724 | 3.127 | 2.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | SOLUSD | H4 | 5Y | 28 | +7.4 | +0.265 ±0.591 | 1.763 | 4.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | SOLUSD | H4 | 10Y | 28 | +7.4 | +0.265 ±0.591 | 1.763 | 4.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | XMRUSD | H4 | 3Y | 11 | -0.3 | -0.026 ±0.695 | 0.95 | 3.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | XMRUSD | H4 | 5Y | 11 | -0.3 | -0.026 ±0.695 | 0.95 | 3.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.0 | XMRUSD | H4 | 10Y | 11 | -0.3 | -0.026 ±0.695 | 0.95 | 3.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | BTCUSD | H4 | 3Y | 29 | +2.4 | +0.084 ±0.308 | 1.265 | 2.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | BTCUSD | H4 | 5Y | 41 | +7.7 | +0.187 ±0.333 | 1.587 | 3.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | BTCUSD | H4 | 10Y | 69 | +16.0 | +0.233 ±0.286 | 1.653 | 5.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | ETHUSD | H4 | 3Y | 28 | +2.1 | +0.075 ±0.466 | 1.192 | 3.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | ETHUSD | H4 | 5Y | 40 | +1.8 | +0.046 ±0.363 | 1.113 | 6.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | ETHUSD | H4 | 10Y | 71 | +1.5 | +0.021 ±0.253 | 1.048 | 7.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | XRPUSD | H4 | 3Y | 24 | +30.1 | +1.255 ±2.325 | 4.082 | 6.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | XRPUSD | H4 | 5Y | 38 | +31.7 | +0.835 ±1.474 | 3.267 | 7.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | XRPUSD | H4 | 10Y | 63 | +58.8 | +0.933 ±1.047 | 3.021 | 9.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | SOLUSD | H4 | 3Y | 22 | +9.4 | +0.427 ±0.600 | 3.039 | 2.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | SOLUSD | H4 | 5Y | 28 | +5.6 | +0.201 ±0.491 | 1.673 | 3.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | SOLUSD | H4 | 10Y | 28 | +5.6 | +0.201 ±0.491 | 1.673 | 3.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | XMRUSD | H4 | 3Y | 11 | -0.3 | -0.030 ±0.572 | 0.931 | 2.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | XMRUSD | H4 | 5Y | 11 | -0.3 | -0.030 ±0.572 | 0.931 | 2.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=2.5 | XMRUSD | H4 | 10Y | 11 | -0.3 | -0.030 ±0.572 | 0.931 | 2.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | BTCUSD | H4 | 3Y | 29 | +2.2 | +0.075 ±0.255 | 1.289 | 2.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | BTCUSD | H4 | 5Y | 41 | +6.5 | +0.160 ±0.278 | 1.608 | 2.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | BTCUSD | H4 | 10Y | 69 | +13.5 | +0.196 ±0.239 | 1.663 | 4.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | ETHUSD | H4 | 3Y | 28 | +1.8 | +0.066 ±0.389 | 1.204 | 3.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | ETHUSD | H4 | 5Y | 40 | +3.1 | +0.078 ±0.298 | 1.259 | 4.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | ETHUSD | H4 | 10Y | 71 | +2.3 | +0.033 ±0.211 | 1.092 | 5.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | XRPUSD | H4 | 3Y | 23 | +27.7 | +1.206 ±2.037 | 5.704 | 2.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | XRPUSD | H4 | 5Y | 37 | +29.1 | +0.786 ±1.272 | 4.073 | 4.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | XRPUSD | H4 | 10Y | 62 | +52.3 | +0.844 ±0.897 | 3.363 | 7.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | SOLUSD | H4 | 3Y | 22 | +7.8 | +0.355 ±0.514 | 2.947 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | SOLUSD | H4 | 5Y | 28 | +4.6 | +0.165 ±0.420 | 1.639 | 3.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | SOLUSD | H4 | 10Y | 28 | +4.6 | +0.165 ±0.420 | 1.639 | 3.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | XMRUSD | H4 | 3Y | 11 | -0.4 | -0.039 ±0.490 | 0.897 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | XMRUSD | H4 | 5Y | 11 | -0.4 | -0.039 ±0.490 | 0.897 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | sl_atr=3.0 | XMRUSD | H4 | 10Y | 11 | -0.4 | -0.039 ±0.490 | 0.897 | 2.5 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v1|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|base|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|3Y: 19 of 36 months without bars (2023-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|XMRUSD|H4|3Y: 19 of 36 months without bars (2023-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.0|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|XMRUSD|H4|3Y: 19 of 36 months without bars (2023-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=2.5|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|XMRUSD|H4|3Y: 19 of 36 months without bars (2023-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|sl_atr=3.0|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
