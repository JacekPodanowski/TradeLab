# JOB auto-placebo-index_orb-v7 | placebo | index_orb@v7 | 2026-10-27 13:44 UTC | 8 runs in 99s
Q: Does index_orb@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v7 | base | 5Y | 261 | +157.0 | +0.602 ±0.254 | screen ✓ |
| index_orb@v7 | base | 10Y | 464 | +212.7 | +0.458 ±0.190 | screen ✓ |
| index_orb@v7 | flip | 5Y | 261 | -48.0 | -0.184 ±0.187 |  |
| index_orb@v7 | flip | 10Y | 464 | -90.2 | -0.194 ±0.144 |  |
| index_orb@v7 | anytime_long | 5Y | 229 | +69.3 | +0.303 ±0.280 | screen ✓ |
| index_orb@v7 | anytime_long | 10Y | 405 | +69.3 | +0.171 ±0.197 | screen ✓ |
| index_orb@v7 | anytime_short | 5Y | 222 | +44.8 | +0.202 ±0.298 | screen ✓ |
| index_orb@v7 | anytime_short | 10Y | 385 | +51.6 | +0.134 ±0.230 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v7 | 5Y | 261 | +0.602 | -0.184 | +0.210 | +0.389 | 0.001 | beats the placebo |
| index_orb@v7 | 10Y | 464 | +0.458 | -0.194 | +0.133 | +0.266 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| index_orb@v7 (timing) | 5Y | 261 | 451 | +0.558 | +0.288 | +0.294 | +0.419 | 0.001 | beats any moment |
| index_orb@v7 (timing) | 10Y | 464 | 790 | +0.485 | +0.261 | +0.259 | +0.368 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v7 | base | NAS100 | M5 | 5Y | 261 | +157.0 | +0.602 ±0.254 | 1.956 | 24.3 |  |
| index_orb@v7 | base | NAS100 | M5 | 10Y | 464 | +212.7 | +0.458 ±0.190 | 1.692 | 24.3 |  |
| index_orb@v7 | flip | NAS100 | M5 | 5Y | 261 | -48.0 | -0.184 ±0.187 | 0.764 | 74.4 |  |
| index_orb@v7 | flip | NAS100 | M5 | 10Y | 464 | -90.2 | -0.194 ±0.144 | 0.755 | 95.1 |  |
| index_orb@v7 | anytime_long | NAS100 | M5 | 5Y | 229 | +69.3 | +0.303 ±0.280 | 1.404 | 32.4 |  |
| index_orb@v7 | anytime_long | NAS100 | M5 | 10Y | 405 | +69.3 | +0.171 ±0.197 | 1.224 | 32.4 |  |
| index_orb@v7 | anytime_short | NAS100 | M5 | 5Y | 222 | +44.8 | +0.202 ±0.298 | 1.257 | 16.9 |  |
| index_orb@v7 | anytime_short | NAS100 | M5 | 10Y | 385 | +51.6 | +0.134 ±0.230 | 1.163 | 35.1 |  |
