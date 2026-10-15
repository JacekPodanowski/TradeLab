# JOB auto-placebo-tokyo_fix_gotobi-v2 | placebo | tokyo_fix_gotobi@v2 | 2026-10-15 12:44 UTC | 18 runs in 77s
Q: Does tokyo_fix_gotobi@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v2 | base | 5Y | 1071 | +150.3 | +0.140 ±0.033 | screen ✓ |
| tokyo_fix_gotobi@v2 | base | 10Y | 2139 | +293.9 | +0.137 ±0.105 | screen ✓ |
| tokyo_fix_gotobi@v2 | flip | 5Y | 1071 | -350.8 | -0.328 ±0.028 |  |
| tokyo_fix_gotobi@v2 | flip | 10Y | 2139 | -578.2 | -0.270 ±0.018 |  |
| tokyo_fix_gotobi@v2 | anytime | 5Y | 1071 | +150.3 | +0.140 ±0.033 | screen ✓ |
| tokyo_fix_gotobi@v2 | anytime | 10Y | 2139 | +293.9 | +0.137 ±0.105 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v2 | 5Y | 1071 | +0.140 | -0.328 | -0.093 | -0.063 | 0.001 | beats the placebo |
| tokyo_fix_gotobi@v2 | 10Y | 2139 | +0.137 | -0.270 | -0.061 | -0.018 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v2 (timing) | 5Y | 1071 | 1071 | +0.140 | +0.140 | +0.140 | +0.140 | 1.000 | no better than any moment its filters allow |
| tokyo_fix_gotobi@v2 (timing) | 10Y | 2139 | 2139 | +0.137 | +0.137 | +0.137 | +0.137 | 1.000 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v2 | base | USDJPY | M5 | 5Y | 357 | +60.3 | +0.169 ±0.057 | 2.012 | 4.5 |  |
| tokyo_fix_gotobi@v2 | base | USDJPY | M5 | 10Y | 713 | +73.1 | +0.102 ±0.039 | 1.661 | 6.2 |  |
| tokyo_fix_gotobi@v2 | base | EURJPY | M5 | 5Y | 357 | +51.9 | +0.145 ±0.052 | 1.935 | 3.4 |  |
| tokyo_fix_gotobi@v2 | base | EURJPY | M5 | 10Y | 713 | +63.3 | +0.089 ±0.051 | 1.537 | 7.6 |  |
| tokyo_fix_gotobi@v2 | base | GBPJPY | M5 | 5Y | 357 | +38.0 | +0.107 ±0.060 | 1.509 | 7.5 |  |
| tokyo_fix_gotobi@v2 | base | GBPJPY | M5 | 10Y | 713 | +157.5 | +0.221 ±0.308 | 2.006 | 17.3 |  |
| tokyo_fix_gotobi@v2 | flip | USDJPY | M5 | 5Y | 357 | -107.9 | -0.302 ±0.048 | 0.253 | 108.4 |  |
| tokyo_fix_gotobi@v2 | flip | USDJPY | M5 | 10Y | 713 | -172.8 | -0.242 ±0.030 | 0.262 | 173.4 |  |
| tokyo_fix_gotobi@v2 | flip | EURJPY | M5 | 5Y | 357 | -115.0 | -0.322 ±0.046 | 0.205 | 116.0 |  |
| tokyo_fix_gotobi@v2 | flip | EURJPY | M5 | 10Y | 713 | -182.7 | -0.256 ±0.030 | 0.245 | 183.7 |  |
| tokyo_fix_gotobi@v2 | flip | GBPJPY | M5 | 5Y | 357 | -128.0 | -0.358 ±0.051 | 0.211 | 129.3 |  |
| tokyo_fix_gotobi@v2 | flip | GBPJPY | M5 | 10Y | 713 | -222.7 | -0.312 ±0.034 | 0.23 | 224.1 |  |
| tokyo_fix_gotobi@v2 | anytime | USDJPY | M5 | 5Y | 357 | +60.3 | +0.169 ±0.057 | 2.012 | 4.5 |  |
| tokyo_fix_gotobi@v2 | anytime | USDJPY | M5 | 10Y | 713 | +73.1 | +0.102 ±0.039 | 1.661 | 6.2 |  |
| tokyo_fix_gotobi@v2 | anytime | EURJPY | M5 | 5Y | 357 | +51.9 | +0.145 ±0.052 | 1.935 | 3.4 |  |
| tokyo_fix_gotobi@v2 | anytime | EURJPY | M5 | 10Y | 713 | +63.3 | +0.089 ±0.051 | 1.537 | 7.6 |  |
| tokyo_fix_gotobi@v2 | anytime | GBPJPY | M5 | 5Y | 357 | +38.0 | +0.107 ±0.060 | 1.509 | 7.5 |  |
| tokyo_fix_gotobi@v2 | anytime | GBPJPY | M5 | 10Y | 713 | +157.5 | +0.221 ±0.308 | 2.006 | 17.3 |  |
