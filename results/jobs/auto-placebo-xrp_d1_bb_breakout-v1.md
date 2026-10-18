# JOB auto-placebo-xrp_d1_bb_breakout-v1 | placebo | xrp_d1_bb_breakout@v1 | 2026-10-18 22:21 UTC | 6 runs in 6s
Q: Does xrp_d1_bb_breakout@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | base | 5Y | 36 | +26.6 | +0.738 ±1.007 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | base | 10Y | 60 | +39.5 | +0.659 ±0.712 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | flip | 5Y | 44 | -11.5 | -0.261 ±0.137 | n<100 |
| xrp_d1_bb_breakout@v1 | flip | 10Y | 72 | -23.1 | -0.321 ±0.141 | n<100 |
| xrp_d1_bb_breakout@v1 | anytime | 5Y | 1173 | -34.4 | -0.029 ±0.032 |  |
| xrp_d1_bb_breakout@v1 | anytime | 10Y | 1801 | -66.9 | -0.037 ±0.028 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | 5Y | 36 (0 + 8 unpaired) | +0.738 | -0.295 | +0.125 | +0.670 | 0.018 | too few to conclude |
| xrp_d1_bb_breakout@v1 | 10Y | 59 (1 + 13 unpaired) | +0.715 | -0.335 | +0.194 | +0.623 | 0.015 | too few to conclude |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 (timing) | 5Y | 36 | 1173 | +0.738 | -0.029 | -0.053 | +0.059 | 0.001 | too few to conclude |
| xrp_d1_bb_breakout@v1 (timing) | 10Y | 60 | 1801 | +0.659 | -0.037 | -0.065 | +0.204 | 0.001 | too few to conclude |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | base | XRPUSD | H4 | 5Y | 36 | +26.6 | +0.738 ±1.007 | 4.971 | 3.2 | n<100 |
| xrp_d1_bb_breakout@v1 | base | XRPUSD | H4 | 10Y | 60 | +39.5 | +0.659 ±0.712 | 3.229 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout@v1 | flip | XRPUSD | H4 | 5Y | 44 | -11.5 | -0.261 ±0.137 | 0.269 | 12.3 | n<100 |
| xrp_d1_bb_breakout@v1 | flip | XRPUSD | H4 | 10Y | 72 | -23.1 | -0.321 ±0.141 | 0.276 | 23.8 | n<100 ! |
| xrp_d1_bb_breakout@v1 | anytime | XRPUSD | H4 | 5Y | 1173 | -34.4 | -0.029 ±0.032 | 0.577 | 56.4 |  |
| xrp_d1_bb_breakout@v1 | anytime | XRPUSD | H4 | 10Y | 1801 | -66.9 | -0.037 ±0.028 | 0.58 | 95.3 | ! |

Data warnings:
- xrp_d1_bb_breakout@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|flip|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|anytime|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
