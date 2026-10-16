# JOB auto-placebo-tokyo_fix_gotobi-v4 | placebo | tokyo_fix_gotobi@v4 | 2026-10-16 00:56 UTC | 18 runs in 78s
Q: Does tokyo_fix_gotobi@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v4 | base | 5Y | 813 | +102.9 | +0.127 ±0.042 | screen ✓ |
| tokyo_fix_gotobi@v4 | base | 10Y | 1629 | +107.5 | +0.066 ±0.027 | screen ✓ |
| tokyo_fix_gotobi@v4 | flip | 5Y | 813 | -282.3 | -0.347 ±0.037 |  |
| tokyo_fix_gotobi@v4 | flip | 10Y | 1629 | -472.5 | -0.290 ±0.024 |  |
| tokyo_fix_gotobi@v4 | anytime | 5Y | 813 | +102.9 | +0.127 ±0.042 | screen ✓ |
| tokyo_fix_gotobi@v4 | anytime | 10Y | 1629 | +107.5 | +0.066 ±0.027 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v4 | 5Y | 813 | +0.127 | -0.347 | -0.110 | -0.069 | 0.001 | beats the placebo |
| tokyo_fix_gotobi@v4 | 10Y | 1629 | +0.066 | -0.290 | -0.112 | -0.086 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v4 (timing) | 5Y | 813 | 813 | +0.127 | +0.127 | +0.127 | +0.127 | 1.000 | no better than any moment its filters allow |
| tokyo_fix_gotobi@v4 (timing) | 10Y | 1629 | 1629 | +0.066 | +0.066 | +0.066 | +0.066 | 1.000 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v4 | base | USDJPY | M5 | 5Y | 271 | +40.1 | +0.148 ±0.074 | 1.716 | 5.4 |  |
| tokyo_fix_gotobi@v4 | base | USDJPY | M5 | 10Y | 543 | +50.7 | +0.093 ±0.045 | 1.508 | 5.6 |  |
| tokyo_fix_gotobi@v4 | base | EURJPY | M5 | 5Y | 271 | +38.2 | +0.141 ±0.067 | 1.761 | 3.6 |  |
| tokyo_fix_gotobi@v4 | base | EURJPY | M5 | 10Y | 543 | +37.2 | +0.068 ±0.043 | 1.351 | 8.4 |  |
| tokyo_fix_gotobi@v4 | base | GBPJPY | M5 | 5Y | 271 | +24.6 | +0.091 ±0.076 | 1.363 | 13.8 |  |
| tokyo_fix_gotobi@v4 | base | GBPJPY | M5 | 10Y | 543 | +19.7 | +0.036 ±0.053 | 1.137 | 15.9 |  |
| tokyo_fix_gotobi@v4 | flip | USDJPY | M5 | 5Y | 271 | -83.5 | -0.308 ±0.065 | 0.308 | 84.0 |  |
| tokyo_fix_gotobi@v4 | flip | USDJPY | M5 | 10Y | 543 | -140.8 | -0.259 ±0.040 | 0.3 | 141.3 |  |
| tokyo_fix_gotobi@v4 | flip | EURJPY | M5 | 5Y | 271 | -94.7 | -0.349 ±0.060 | 0.229 | 95.1 |  |
| tokyo_fix_gotobi@v4 | flip | EURJPY | M5 | 10Y | 543 | -151.3 | -0.279 ±0.040 | 0.274 | 151.8 |  |
| tokyo_fix_gotobi@v4 | flip | GBPJPY | M5 | 5Y | 271 | -104.1 | -0.384 ±0.068 | 0.244 | 105.2 |  |
| tokyo_fix_gotobi@v4 | flip | GBPJPY | M5 | 10Y | 543 | -180.4 | -0.332 ±0.045 | 0.27 | 181.5 |  |
| tokyo_fix_gotobi@v4 | anytime | USDJPY | M5 | 5Y | 271 | +40.1 | +0.148 ±0.074 | 1.716 | 5.4 |  |
| tokyo_fix_gotobi@v4 | anytime | USDJPY | M5 | 10Y | 543 | +50.7 | +0.093 ±0.045 | 1.508 | 5.6 |  |
| tokyo_fix_gotobi@v4 | anytime | EURJPY | M5 | 5Y | 271 | +38.2 | +0.141 ±0.067 | 1.761 | 3.6 |  |
| tokyo_fix_gotobi@v4 | anytime | EURJPY | M5 | 10Y | 543 | +37.2 | +0.068 ±0.043 | 1.351 | 8.4 |  |
| tokyo_fix_gotobi@v4 | anytime | GBPJPY | M5 | 5Y | 271 | +24.6 | +0.091 ±0.076 | 1.363 | 13.8 |  |
| tokyo_fix_gotobi@v4 | anytime | GBPJPY | M5 | 10Y | 543 | +19.7 | +0.036 ±0.053 | 1.137 | 15.9 |  |
