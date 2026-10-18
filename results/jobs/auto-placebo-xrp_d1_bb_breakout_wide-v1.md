# JOB auto-placebo-xrp_d1_bb_breakout_wide-v1 | placebo | xrp_d1_bb_breakout_wide@v1 | 2026-10-18 10:52 UTC | 30 runs in 34s
Q: Does xrp_d1_bb_breakout_wide@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | 5Y | 154 | +39.2 | +0.254 ±0.257 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base | 10Y | 235 | +57.7 | +0.245 ±0.200 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | flip | 5Y | 171 | -25.7 | -0.150 ±0.068 |  |
| xrp_d1_bb_breakout_wide@v1 | flip | 10Y | 264 | -71.6 | -0.271 ±0.065 |  |
| xrp_d1_bb_breakout_wide@v1 | anytime | 5Y | 4227 | -73.7 | -0.017 ±0.010 |  |
| xrp_d1_bb_breakout_wide@v1 | anytime | 10Y | 6007 | -138.0 | -0.023 ±0.009 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | 5Y | 154 (0 + 17 unpaired) | +0.254 | -0.136 | +0.061 | +0.203 | 0.006 | beats the placebo |
| xrp_d1_bb_breakout_wide@v1 | 10Y | 233 (2 + 31 unpaired) | +0.260 | -0.252 | +0.003 | +0.125 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 (timing) | 5Y | 154 | 4227 | +0.254 | -0.017 | -0.022 | +0.023 | 0.001 | beats any moment |
| xrp_d1_bb_breakout_wide@v1 (timing) | 10Y | 235 | 6007 | +0.245 | -0.023 | -0.028 | +0.039 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 5Y | 41 | +4.1 | +0.100 ±0.212 | 1.466 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 10Y | 68 | +10.0 | +0.147 ±0.183 | 1.65 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 5Y | 40 | +2.4 | +0.059 ±0.223 | 1.262 | 3.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 10Y | 70 | +2.0 | +0.028 ±0.162 | 1.105 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 5Y | 36 | +26.6 | +0.738 ±1.007 | 4.971 | 3.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 10Y | 60 | +39.5 | +0.659 ±0.712 | 3.229 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 5Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 10Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 5Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 10Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | BTCUSD | H4 | 5Y | 44 | -2.7 | -0.061 ±0.129 | 0.745 | 4.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | flip | BTCUSD | H4 | 10Y | 75 | -21.2 | -0.283 ±0.117 | 0.323 | 22.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | ETHUSD | H4 | 5Y | 41 | -2.5 | -0.062 ±0.142 | 0.751 | 3.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | flip | ETHUSD | H4 | 10Y | 75 | -18.4 | -0.245 ±0.124 | 0.372 | 19.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | XRPUSD | H4 | 5Y | 44 | -11.5 | -0.261 ±0.137 | 0.269 | 12.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | flip | XRPUSD | H4 | 10Y | 72 | -23.1 | -0.321 ±0.141 | 0.276 | 23.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | SOLUSD | H4 | 5Y | 31 | -7.4 | -0.237 ±0.145 | 0.261 | 8.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | SOLUSD | H4 | 10Y | 31 | -7.4 | -0.237 ±0.145 | 0.261 | 8.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | XMRUSD | H4 | 5Y | 11 | -1.6 | -0.143 ±0.295 | 0.533 | 2.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | flip | XMRUSD | H4 | 10Y | 11 | -1.6 | -0.143 ±0.295 | 0.533 | 2.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | BTCUSD | H4 | 5Y | 974 | -3.6 | -0.004 ±0.011 | 0.914 | 7.7 |  |
| xrp_d1_bb_breakout_wide@v1 | anytime | BTCUSD | H4 | 10Y | 1560 | -11.6 | -0.007 ±0.011 | 0.852 | 19.8 | ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | ETHUSD | H4 | 5Y | 977 | -4.8 | -0.005 ±0.010 | 0.885 | 10.4 |  |
| xrp_d1_bb_breakout_wide@v1 | anytime | ETHUSD | H4 | 10Y | 1543 | -28.6 | -0.019 ±0.008 | 0.653 | 32.8 | ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | XRPUSD | H4 | 5Y | 1173 | -34.4 | -0.029 ±0.032 | 0.577 | 56.4 |  |
| xrp_d1_bb_breakout_wide@v1 | anytime | XRPUSD | H4 | 10Y | 1801 | -66.9 | -0.037 ±0.028 | 0.58 | 95.3 | ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | SOLUSD | H4 | 5Y | 852 | -21.3 | -0.025 ±0.016 | 0.594 | 28.9 | ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | SOLUSD | H4 | 10Y | 852 | -21.3 | -0.025 ±0.016 | 0.594 | 28.9 | ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | XMRUSD | H4 | 5Y | 251 | -9.7 | -0.039 ±0.022 | 0.395 | 9.7 | ! |
| xrp_d1_bb_breakout_wide@v1 | anytime | XMRUSD | H4 | 10Y | 251 | -9.7 | -0.039 ±0.022 | 0.395 | 9.7 | ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|flip|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|flip|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|flip|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|flip|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|flip|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|anytime|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|anytime|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|anytime|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|anytime|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|anytime|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
