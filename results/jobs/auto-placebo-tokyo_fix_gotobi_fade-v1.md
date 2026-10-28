# JOB auto-placebo-tokyo_fix_gotobi_fade-v1 | placebo | tokyo_fix_gotobi_fade@v1 | 2026-10-28 14:31 UTC | 24 runs in 220s
Q: Does tokyo_fix_gotobi_fade@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | 5Y | 1164 | +195.8 | +0.168 ±0.031 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | base | 10Y | 2340 | +213.8 | +0.091 ±0.019 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | flip | 5Y | 1164 | -400.2 | -0.344 ±0.026 |  |
| tokyo_fix_gotobi_fade@v1 | flip | 10Y | 2340 | -641.5 | -0.274 ±0.017 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | 5Y | 5184 | -212.7 | -0.041 ±0.016 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | 10Y | 10360 | -582.3 | -0.056 ±0.010 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | 5Y | 1164 | +0.168 | -0.344 | -0.088 | -0.058 | 0.001 | beats the placebo |
| tokyo_fix_gotobi_fade@v1 | 10Y | 2340 | +0.091 | -0.274 | -0.091 | -0.072 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 (timing) | 5Y | 1164 | 5184 | +0.168 | -0.041 | -0.041 | -0.011 | 0.001 | beats any moment |
| tokyo_fix_gotobi_fade@v1 (timing) | 10Y | 2340 | 10360 | +0.091 | -0.056 | -0.057 | -0.037 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 5Y | 291 | +52.9 | +0.182 ±0.065 | 2.07 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 10Y | 585 | +63.0 | +0.108 ±0.039 | 1.683 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 5Y | 291 | +52.9 | +0.182 ±0.065 | 2.07 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 10Y | 585 | +63.0 | +0.108 ±0.039 | 1.683 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 5Y | 291 | +45.0 | +0.155 ±0.058 | 2.028 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 10Y | 585 | +44.0 | +0.075 ±0.037 | 1.452 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 5Y | 291 | +45.0 | +0.155 ±0.058 | 2.028 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 10Y | 585 | +44.0 | +0.075 ±0.037 | 1.452 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | flip | USDJPY | M1 | 5Y | 291 | -96.7 | -0.332 ±0.053 | 0.226 | 97.5 |  |
| tokyo_fix_gotobi_fade@v1 | flip | USDJPY | M1 | 10Y | 585 | -155.8 | -0.266 ±0.033 | 0.24 | 156.7 |  |
| tokyo_fix_gotobi_fade@v1 | flip | USDJPY | M5 | 5Y | 291 | -96.7 | -0.332 ±0.053 | 0.226 | 97.5 |  |
| tokyo_fix_gotobi_fade@v1 | flip | USDJPY | M5 | 10Y | 585 | -155.8 | -0.266 ±0.033 | 0.24 | 156.7 |  |
| tokyo_fix_gotobi_fade@v1 | flip | EURJPY | M1 | 5Y | 291 | -103.4 | -0.355 ±0.049 | 0.172 | 104.1 |  |
| tokyo_fix_gotobi_fade@v1 | flip | EURJPY | M1 | 10Y | 585 | -164.9 | -0.282 ±0.033 | 0.223 | 165.6 |  |
| tokyo_fix_gotobi_fade@v1 | flip | EURJPY | M5 | 5Y | 291 | -103.4 | -0.355 ±0.049 | 0.172 | 104.1 |  |
| tokyo_fix_gotobi_fade@v1 | flip | EURJPY | M5 | 10Y | 585 | -164.9 | -0.282 ±0.033 | 0.223 | 165.6 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | USDJPY | M1 | 5Y | 1296 | -32.0 | -0.025 ±0.033 | 0.914 | 32.9 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | USDJPY | M1 | 10Y | 2590 | -112.3 | -0.043 ±0.020 | 0.824 | 114.2 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | USDJPY | M5 | 5Y | 1296 | -31.9 | -0.025 ±0.034 | 0.914 | 32.8 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | USDJPY | M5 | 10Y | 2590 | -112.4 | -0.043 ±0.020 | 0.824 | 114.3 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | EURJPY | M1 | 5Y | 1296 | -74.5 | -0.058 ±0.032 | 0.804 | 75.6 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | EURJPY | M1 | 10Y | 2590 | -178.9 | -0.069 ±0.020 | 0.736 | 181.8 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | EURJPY | M5 | 5Y | 1296 | -74.4 | -0.057 ±0.032 | 0.805 | 75.4 |  |
| tokyo_fix_gotobi_fade@v1 | anytime | EURJPY | M5 | 10Y | 2590 | -178.7 | -0.069 ±0.020 | 0.736 | 181.6 |  |
