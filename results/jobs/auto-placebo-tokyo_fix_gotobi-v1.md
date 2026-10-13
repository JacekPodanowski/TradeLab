# JOB auto-placebo-tokyo_fix_gotobi-v1 | placebo | tokyo_fix_gotobi@v1 | 2026-10-13 12:36 UTC | 18 runs in 70s
Q: Does tokyo_fix_gotobi@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |
| tokyo_fix_gotobi@v1 | flip | 5Y | 813 | -295.5 | -0.363 ±0.030 |  |
| tokyo_fix_gotobi@v1 | flip | 10Y | 1629 | -474.7 | -0.291 ±0.020 |  |
| tokyo_fix_gotobi@v1 | anytime | 5Y | 813 | +134.9 | +0.166 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | anytime | 10Y | 1629 | +126.4 | +0.078 ±0.023 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | 5Y | 813 | +0.166 | -0.363 | -0.098 | -0.063 | 0.001 | beats the placebo |
| tokyo_fix_gotobi@v1 | 10Y | 1629 | +0.078 | -0.291 | -0.106 | -0.084 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 (timing) | 5Y | 813 | 813 | +0.166 | +0.166 | +0.166 | +0.166 | 1.000 | no better than any moment its filters allow |
| tokyo_fix_gotobi@v1 (timing) | 10Y | 1629 | 1629 | +0.078 | +0.078 | +0.078 | +0.078 | 1.000 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | flip | USDJPY | M5 | 5Y | 271 | -91.7 | -0.338 ±0.053 | 0.199 | 91.8 |  |
| tokyo_fix_gotobi@v1 | flip | USDJPY | M5 | 10Y | 543 | -141.9 | -0.261 ±0.033 | 0.225 | 141.9 |  |
| tokyo_fix_gotobi@v1 | flip | EURJPY | M5 | 5Y | 271 | -95.7 | -0.353 ±0.048 | 0.149 | 96.0 |  |
| tokyo_fix_gotobi@v1 | flip | EURJPY | M5 | 10Y | 543 | -149.0 | -0.274 ±0.033 | 0.211 | 149.3 |  |
| tokyo_fix_gotobi@v1 | flip | GBPJPY | M5 | 5Y | 271 | -108.1 | -0.399 ±0.055 | 0.159 | 108.6 |  |
| tokyo_fix_gotobi@v1 | flip | GBPJPY | M5 | 10Y | 543 | -183.8 | -0.339 ±0.037 | 0.191 | 184.4 |  |
| tokyo_fix_gotobi@v1 | anytime | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | anytime | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | anytime | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | anytime | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | anytime | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | anytime | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
