# JOB auto-placebo-tokyo_fix_gotobi-v5 | placebo | tokyo_fix_gotobi@v5 | 2026-10-16 06:48 UTC | 18 runs in 72s
Q: Does tokyo_fix_gotobi@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | 5Y | 813 | +94.6 | +0.116 ±0.024 | screen ✓ |
| tokyo_fix_gotobi@v5 | base | 10Y | 1629 | +95.4 | +0.059 ±0.015 | screen ✓ |
| tokyo_fix_gotobi@v5 | flip | 5Y | 813 | -216.6 | -0.266 ±0.023 |  |
| tokyo_fix_gotobi@v5 | flip | 10Y | 1629 | -334.6 | -0.205 ±0.015 |  |
| tokyo_fix_gotobi@v5 | anytime | 5Y | 813 | +94.6 | +0.116 ±0.024 | screen ✓ |
| tokyo_fix_gotobi@v5 | anytime | 10Y | 1629 | +95.4 | +0.059 ±0.015 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | 5Y | 813 | +0.116 | -0.266 | -0.074 | -0.049 | 0.001 | beats the placebo |
| tokyo_fix_gotobi@v5 | 10Y | 1629 | +0.059 | -0.205 | -0.073 | -0.058 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 (timing) | 5Y | 813 | 813 | +0.116 | +0.116 | +0.116 | +0.116 | 1.000 | no better than any moment its filters allow |
| tokyo_fix_gotobi@v5 (timing) | 10Y | 1629 | 1629 | +0.059 | +0.059 | +0.059 | +0.059 | 1.000 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
| tokyo_fix_gotobi@v5 | flip | USDJPY | M5 | 5Y | 271 | -67.9 | -0.251 ±0.040 | 0.184 | 67.9 |  |
| tokyo_fix_gotobi@v5 | flip | USDJPY | M5 | 10Y | 543 | -100.7 | -0.185 ±0.024 | 0.215 | 100.7 |  |
| tokyo_fix_gotobi@v5 | flip | EURJPY | M5 | 5Y | 271 | -68.9 | -0.254 ±0.036 | 0.142 | 69.1 |  |
| tokyo_fix_gotobi@v5 | flip | EURJPY | M5 | 10Y | 543 | -104.3 | -0.192 ±0.024 | 0.204 | 104.5 |  |
| tokyo_fix_gotobi@v5 | flip | GBPJPY | M5 | 5Y | 271 | -79.8 | -0.294 ±0.042 | 0.15 | 80.2 |  |
| tokyo_fix_gotobi@v5 | flip | GBPJPY | M5 | 10Y | 543 | -129.5 | -0.239 ±0.028 | 0.195 | 129.9 |  |
| tokyo_fix_gotobi@v5 | anytime | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v5 | anytime | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v5 | anytime | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v5 | anytime | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v5 | anytime | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v5 | anytime | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
