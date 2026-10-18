# JOB auto-placebo-concretum_donchian_trend-v1 | placebo | concretum_donchian_trend@v1 | 2026-10-18 22:19 UTC | 12 runs in 21s
Q: Does concretum_donchian_trend@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | base | 5Y | 29 | +5.8 | +0.202 ±0.716 | n<100 |
| concretum_donchian_trend@v1 | base | 10Y | 41 | +115.1 | +2.808 ±3.035 | n<100 screen ✓ |
| concretum_donchian_trend@v1 | flip | 5Y | 93 | -19.8 | -0.213 ±0.268 | n<100 |
| concretum_donchian_trend@v1 | flip | 10Y | 192 | -109.1 | -0.568 ±0.177 |  |
| concretum_donchian_trend@v1 | anytime | 5Y | 1739 | -14.0 | -0.008 ±0.023 |  |
| concretum_donchian_trend@v1 | anytime | 10Y | 2802 | -61.5 | -0.022 ±0.056 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | 5Y | 28 (1 + 65 unpaired) | +0.245 | -0.318 | -0.048 | +0.457 | 0.174 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| concretum_donchian_trend@v1 | 10Y | 38 (3 + 154 unpaired) | +3.114 | -0.620 | +1.256 | +2.943 | 0.024 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 (timing) | 5Y | 29 | 1739 | +0.202 | -0.008 | -0.031 | +0.228 | 0.063 | too few to conclude |
| concretum_donchian_trend@v1 (timing) | 10Y | 41 | 2802 | +2.808 | -0.022 | -0.082 | +0.263 | 0.001 | too few to conclude |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| concretum_donchian_trend@v1 | base | BTCUSD | H4 | 5Y | 13 | +5.0 | +0.383 ±1.236 | 1.515 | 6.4 | n<100 |
| concretum_donchian_trend@v1 | base | BTCUSD | H4 | 10Y | 20 | +70.0 | +3.499 ±4.370 | 4.813 | 8.2 | n<100 ! |
| concretum_donchian_trend@v1 | base | ETHUSD | H4 | 5Y | 16 | +0.9 | +0.055 ±0.857 | 1.076 | 9.8 | n<100 |
| concretum_donchian_trend@v1 | base | ETHUSD | H4 | 10Y | 21 | +45.2 | +2.150 ±4.309 | 3.155 | 12.7 | n<100 ! |
| concretum_donchian_trend@v1 | flip | BTCUSD | H4 | 5Y | 44 | -7.2 | -0.165 ±0.392 | 0.792 | 20.2 | n<100 |
| concretum_donchian_trend@v1 | flip | BTCUSD | H4 | 10Y | 99 | -54.9 | -0.554 ±0.254 | 0.444 | 64.4 | n<100 ! |
| concretum_donchian_trend@v1 | flip | ETHUSD | H4 | 5Y | 49 | -12.6 | -0.257 ±0.369 | 0.69 | 13.3 | n<100 |
| concretum_donchian_trend@v1 | flip | ETHUSD | H4 | 10Y | 93 | -54.2 | -0.583 ±0.247 | 0.409 | 54.2 | n<100 ! |
| concretum_donchian_trend@v1 | anytime | BTCUSD | H4 | 5Y | 858 | -6.2 | -0.007 ±0.036 | 0.938 | 26.0 |  |
| concretum_donchian_trend@v1 | anytime | BTCUSD | H4 | 10Y | 1384 | -10.5 | -0.008 ±0.082 | 0.948 | 70.7 | ! |
| concretum_donchian_trend@v1 | anytime | ETHUSD | H4 | 5Y | 881 | -7.8 | -0.009 ±0.028 | 0.921 | 23.3 |  |
| concretum_donchian_trend@v1 | anytime | ETHUSD | H4 | 10Y | 1418 | -51.0 | -0.036 ±0.075 | 0.773 | 113.7 | ! |

Data warnings:
- concretum_donchian_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
