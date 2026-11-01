# JOB auto-placebo-xrp_d1_bb_breakout_wide-v2 | placebo | xrp_d1_bb_breakout_wide@v2 | 2026-11-01 08:46 UTC | 30 runs in 36s
Q: Does xrp_d1_bb_breakout_wide@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | 5Y | 160 | +126.3 | +0.789 ±0.852 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | base | 10Y | 249 | +169.0 | +0.679 ±0.596 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | flip | 5Y | 195 | -51.1 | -0.262 ±0.133 |  |
| xrp_d1_bb_breakout_wide@v2 | flip | 10Y | 302 | -117.2 | -0.388 ±0.113 |  |
| xrp_d1_bb_breakout_wide@v2 | anytime | 5Y | 4346 | -322.1 | -0.074 ±0.034 |  |
| xrp_d1_bb_breakout_wide@v2 | anytime | 10Y | 6198 | -554.6 | -0.089 ±0.031 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | 5Y | 160 (0 + 35 unpaired) | +0.789 | -0.246 | +0.297 | +0.687 | 0.011 | beats the placebo |
| xrp_d1_bb_breakout_wide@v2 | 10Y | 243 (6 + 59 unpaired) | +0.667 | -0.380 | +0.149 | +0.454 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 (timing) | 5Y | 160 | 4346 | +0.789 | -0.074 | -0.088 | +0.072 | 0.001 | beats any moment |
| xrp_d1_bb_breakout_wide@v2 (timing) | 10Y | 249 | 6198 | +0.679 | -0.089 | -0.107 | +0.133 | 0.001 | beats any moment |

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
| xrp_d1_bb_breakout_wide@v2 | flip | BTCUSD | H4 | 5Y | 49 | -3.5 | -0.072 ±0.274 | 0.877 | 8.3 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | flip | BTCUSD | H4 | 10Y | 89 | -27.5 | -0.309 ±0.221 | 0.579 | 32.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | flip | ETHUSD | H4 | 5Y | 45 | +0.3 | +0.008 ±0.322 | 1.013 | 5.5 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | flip | ETHUSD | H4 | 10Y | 84 | -26.3 | -0.313 ±0.236 | 0.586 | 32.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | flip | XRPUSD | H4 | 5Y | 52 | -24.0 | -0.461 ±0.225 | 0.37 | 25.2 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | flip | XRPUSD | H4 | 10Y | 80 | -39.5 | -0.494 ±0.202 | 0.383 | 40.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | flip | SOLUSD | H4 | 5Y | 36 | -20.0 | -0.556 ±0.271 | 0.319 | 26.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | flip | SOLUSD | H4 | 10Y | 36 | -20.0 | -0.556 ±0.271 | 0.319 | 26.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | flip | XMRUSD | H4 | 5Y | 13 | -3.9 | -0.297 ±0.498 | 0.562 | 5.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | flip | XMRUSD | H4 | 10Y | 13 | -3.9 | -0.297 ±0.498 | 0.562 | 5.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | BTCUSD | H4 | 5Y | 989 | -21.8 | -0.022 ±0.041 | 0.873 | 30.0 |  |
| xrp_d1_bb_breakout_wide@v2 | anytime | BTCUSD | H4 | 10Y | 1598 | -57.0 | -0.036 ±0.041 | 0.819 | 81.2 | ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | ETHUSD | H4 | 5Y | 1014 | -24.5 | -0.024 ±0.037 | 0.855 | 40.7 |  |
| xrp_d1_bb_breakout_wide@v2 | anytime | ETHUSD | H4 | 10Y | 1592 | -110.4 | -0.069 ±0.030 | 0.653 | 123.6 | ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | XRPUSD | H4 | 5Y | 1200 | -145.8 | -0.121 ±0.107 | 0.51 | 202.1 |  |
| xrp_d1_bb_breakout_wide@v2 | anytime | XRPUSD | H4 | 10Y | 1865 | -257.2 | -0.138 ±0.090 | 0.552 | 334.5 | ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | SOLUSD | H4 | 5Y | 880 | -93.2 | -0.106 ±0.051 | 0.537 | 107.7 | ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | SOLUSD | H4 | 10Y | 880 | -93.2 | -0.106 ±0.051 | 0.537 | 107.7 | ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | XMRUSD | H4 | 5Y | 263 | -36.8 | -0.140 ±0.073 | 0.387 | 38.0 | ! |
| xrp_d1_bb_breakout_wide@v2 | anytime | XMRUSD | H4 | 10Y | 263 | -36.8 | -0.140 ±0.073 | 0.387 | 38.0 | ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v2|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|base|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|flip|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|flip|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|flip|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|flip|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|flip|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|flip|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|flip|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|anytime|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|anytime|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|anytime|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|anytime|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|anytime|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|anytime|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|anytime|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
