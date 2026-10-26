# JOB auto-placebo-index_orb-v6 | placebo | index_orb@v6 | 2026-10-26 17:25 UTC | 8 runs in 153s
Q: Does index_orb@v6's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v6 | base | 5Y | 400 | +127.8 | +0.319 ±0.184 | screen ✓ |
| index_orb@v6 | base | 10Y | 706 | +229.2 | +0.325 ±0.146 | screen ✓ |
| index_orb@v6 | flip | 5Y | 400 | -50.6 | -0.127 ±0.157 |  |
| index_orb@v6 | flip | 10Y | 705 | -164.3 | -0.233 ±0.112 |  |
| index_orb@v6 | anytime_long | 5Y | 346 | +41.3 | +0.119 ±0.214 | screen ✓ |
| index_orb@v6 | anytime_long | 10Y | 618 | +28.0 | +0.045 ±0.154 |  |
| index_orb@v6 | anytime_short | 5Y | 341 | +25.7 | +0.075 ±0.224 |  |
| index_orb@v6 | anytime_short | 10Y | 589 | +22.2 | +0.038 ±0.173 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v6 | 5Y | 400 | +0.320 | -0.127 | +0.095 | +0.233 | 0.003 | beats the placebo |
| index_orb@v6 | 10Y | 705 (1 + 0 unpaired) | +0.323 | -0.233 | +0.043 | +0.147 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| index_orb@v6 (timing) | 5Y | 400 | 687 | +0.328 | +0.163 | +0.166 | +0.266 | 0.004 | beats any moment |
| index_orb@v6 (timing) | 10Y | 706 | 1207 | +0.341 | +0.167 | +0.166 | +0.250 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v6 | base | NAS100 | M5 | 5Y | 400 | +127.8 | +0.319 ±0.184 | 1.476 | 23.1 |  |
| index_orb@v6 | base | NAS100 | M5 | 10Y | 706 | +229.2 | +0.325 ±0.146 | 1.475 | 23.1 |  |
| index_orb@v6 | flip | NAS100 | M5 | 5Y | 400 | -50.6 | -0.127 ±0.157 | 0.835 | 87.0 |  |
| index_orb@v6 | flip | NAS100 | M5 | 10Y | 705 | -164.3 | -0.233 ±0.112 | 0.708 | 181.0 |  |
| index_orb@v6 | anytime_long | NAS100 | M5 | 5Y | 346 | +41.3 | +0.119 ±0.214 | 1.153 | 37.8 |  |
| index_orb@v6 | anytime_long | NAS100 | M5 | 10Y | 618 | +28.0 | +0.045 ±0.154 | 1.057 | 37.8 |  |
| index_orb@v6 | anytime_short | NAS100 | M5 | 5Y | 341 | +25.7 | +0.075 ±0.224 | 1.095 | 36.0 |  |
| index_orb@v6 | anytime_short | NAS100 | M5 | 10Y | 589 | +22.2 | +0.038 ±0.173 | 1.046 | 46.9 |  |
