# JOB auto-placebo-xrp_d1_adx_directional-v1 | placebo | xrp_d1_adx_directional@v1 | 2026-10-18 22:20 UTC | 6 runs in 6s
Q: Does xrp_d1_adx_directional@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | base | 5Y | 30 | +18.7 | +0.625 ±1.020 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | base | 10Y | 59 | +31.6 | +0.535 ±0.608 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | flip | 5Y | 46 | -14.5 | -0.315 ±0.150 | n<100 |
| xrp_d1_adx_directional@v1 | flip | 10Y | 85 | -32.3 | -0.380 ±0.141 | n<100 |
| xrp_d1_adx_directional@v1 | anytime | 5Y | 1567 | -51.4 | -0.033 ±0.020 |  |
| xrp_d1_adx_directional@v1 | anytime | 10Y | 2413 | -103.3 | -0.043 ±0.018 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | 5Y | 29 (1 + 17 unpaired) | +0.643 | -0.270 | +0.045 | +0.644 | 0.052 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xrp_d1_adx_directional@v1 | 10Y | 54 (5 + 31 unpaired) | +0.560 | -0.372 | +0.088 | +0.469 | 0.013 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 (timing) | 5Y | 30 | 1567 | +0.625 | -0.033 | -0.046 | -0.006 | 0.001 | too few to conclude |
| xrp_d1_adx_directional@v1 (timing) | 10Y | 59 | 2413 | +0.535 | -0.043 | -0.059 | +0.041 | 0.001 | too few to conclude |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | base | XRPUSD | H4 | 5Y | 30 | +18.7 | +0.625 ±1.020 | 4.814 | 2.5 | n<100 |
| xrp_d1_adx_directional@v1 | base | XRPUSD | H4 | 10Y | 59 | +31.6 | +0.535 ±0.608 | 3.378 | 5.3 | n<100 ! |
| xrp_d1_adx_directional@v1 | flip | XRPUSD | H4 | 5Y | 46 | -14.5 | -0.315 ±0.150 | 0.266 | 15.5 | n<100 |
| xrp_d1_adx_directional@v1 | flip | XRPUSD | H4 | 10Y | 85 | -32.3 | -0.380 ±0.141 | 0.261 | 33.3 | n<100 ! |
| xrp_d1_adx_directional@v1 | anytime | XRPUSD | H4 | 5Y | 1567 | -51.4 | -0.033 ±0.020 | 0.411 | 65.9 |  |
| xrp_d1_adx_directional@v1 | anytime | XRPUSD | H4 | 10Y | 2413 | -103.3 | -0.043 ±0.018 | 0.429 | 126.0 | ! |

Data warnings:
- xrp_d1_adx_directional@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|flip|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|anytime|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
