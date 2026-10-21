# JOB xrp-wide-band-width | sweep | xrp_d1_bb_breakout_wide@v1 | 2026-10-21 01:23 UTC | 45 runs in 52s
Q: Does a narrower daily Bollinger band (1.8 / 2.0) give the coins' breakout the trades its 3Y and 5Y intervals need?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | 3Y | 111 | +32.4 | +0.292 ±0.343 | +1.39 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | 5Y | 154 | +39.2 | +0.254 ±0.257 | +1.62 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | 10Y | 235 | +57.7 | +0.245 ±0.200 | +1.97 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | 3Y | 159 | +33.8 | +0.213 ±0.246 | +1.41 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | 5Y | 230 | +37.0 | +0.161 ±0.177 | +1.47 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | 10Y | 335 | +55.5 | +0.166 ±0.145 | +1.84 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | 3Y | 141 | +32.2 | +0.228 ±0.275 | +1.35 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | 5Y | 199 | +37.2 | +0.187 ±0.203 | +1.49 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | 10Y | 293 | +54.4 | +0.186 ±0.164 | +1.82 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | BTCUSD | H4 | 3Y | 29 | +1.2 | +0.042 ±0.192 | 1.208 | 1.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | BTCUSD | H4 | 5Y | 41 | +4.1 | +0.100 ±0.212 | 1.466 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | BTCUSD | H4 | 10Y | 68 | +10.0 | +0.147 ±0.183 | 1.65 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | ETHUSD | H4 | 3Y | 28 | +1.4 | +0.051 ±0.290 | 1.211 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | ETHUSD | H4 | 5Y | 40 | +2.4 | +0.059 ±0.223 | 1.262 | 3.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | ETHUSD | H4 | 10Y | 70 | +2.0 | +0.028 ±0.162 | 1.105 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | XRPUSD | H4 | 3Y | 22 | +21.4 | +0.975 ±1.623 | 6.103 | 2.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | XRPUSD | H4 | 5Y | 36 | +26.6 | +0.738 ±1.007 | 4.971 | 3.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | XRPUSD | H4 | 10Y | 60 | +39.5 | +0.659 ±0.712 | 3.229 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | SOLUSD | H4 | 3Y | 22 | +8.1 | +0.369 ±0.394 | 4.6 | 0.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | SOLUSD | H4 | 5Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | SOLUSD | H4 | 10Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | XMRUSD | H4 | 3Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | XMRUSD | H4 | 5Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base (bb_mult=2.2) | XMRUSD | H4 | 10Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | BTCUSD | H4 | 3Y | 39 | +1.7 | +0.045 ±0.166 | 1.224 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | BTCUSD | H4 | 5Y | 59 | +1.9 | +0.033 ±0.162 | 1.144 | 3.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | BTCUSD | H4 | 10Y | 98 | +8.0 | +0.082 ±0.141 | 1.352 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | ETHUSD | H4 | 3Y | 39 | +2.7 | +0.070 ±0.219 | 1.362 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | ETHUSD | H4 | 5Y | 58 | +5.3 | +0.091 ±0.165 | 1.504 | 2.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | ETHUSD | H4 | 10Y | 94 | +6.5 | +0.069 ±0.128 | 1.316 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | XRPUSD | H4 | 3Y | 33 | +18.6 | +0.562 ±1.087 | 3.603 | 3.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | XRPUSD | H4 | 5Y | 54 | +22.0 | +0.408 ±0.677 | 2.919 | 5.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | XRPUSD | H4 | 10Y | 84 | +33.3 | +0.396 ±0.513 | 2.37 | 7.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | SOLUSD | H4 | 3Y | 33 | +8.4 | +0.255 ±0.291 | 2.843 | 1.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | SOLUSD | H4 | 5Y | 44 | +5.4 | +0.122 ±0.233 | 1.606 | 4.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | SOLUSD | H4 | 10Y | 44 | +5.4 | +0.122 ±0.233 | 1.606 | 4.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | XMRUSD | H4 | 3Y | 15 | +2.4 | +0.157 ±0.500 | 1.781 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | XMRUSD | H4 | 5Y | 15 | +2.4 | +0.157 ±0.500 | 1.781 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=1.8 | XMRUSD | H4 | 10Y | 15 | +2.4 | +0.157 ±0.500 | 1.781 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | BTCUSD | H4 | 3Y | 34 | +0.8 | +0.024 ±0.168 | 1.119 | 2.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | BTCUSD | H4 | 5Y | 52 | +1.1 | +0.021 ±0.174 | 1.088 | 3.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | BTCUSD | H4 | 10Y | 88 | +5.0 | +0.057 ±0.149 | 1.225 | 4.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | ETHUSD | H4 | 3Y | 35 | +1.4 | +0.041 ±0.236 | 1.2 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | ETHUSD | H4 | 5Y | 50 | +4.0 | +0.080 ±0.185 | 1.418 | 2.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | ETHUSD | H4 | 10Y | 83 | +3.7 | +0.045 ±0.140 | 1.189 | 4.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | XRPUSD | H4 | 3Y | 29 | +19.3 | +0.666 ±1.236 | 4.056 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | XRPUSD | H4 | 5Y | 48 | +22.8 | +0.475 ±0.761 | 3.134 | 5.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | XRPUSD | H4 | 10Y | 73 | +36.4 | +0.499 ±0.588 | 2.723 | 6.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | SOLUSD | H4 | 3Y | 28 | +8.7 | +0.310 ±0.323 | 3.44 | 1.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | SOLUSD | H4 | 5Y | 34 | +7.4 | +0.217 ±0.283 | 2.215 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | SOLUSD | H4 | 10Y | 34 | +7.4 | +0.217 ±0.283 | 2.215 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | XMRUSD | H4 | 3Y | 15 | +1.9 | +0.127 ±0.499 | 1.573 | 1.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | XMRUSD | H4 | 5Y | 15 | +1.9 | +0.127 ±0.499 | 1.573 | 1.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | bb_mult=2.0 | XMRUSD | H4 | 10Y | 15 | +1.9 | +0.127 ±0.499 | 1.573 | 1.6 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|bb_mult=1.8|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|bb_mult=2.0|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
