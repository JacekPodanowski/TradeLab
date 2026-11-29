# JOB auto-placebo-us_index_preopen_high_opening_drive-v1 | placebo | us_index_preopen_high_opening_drive@v1 | 2026-11-12 20:58 UTC | 6 runs in 16s
Q: Does us_index_preopen_high_opening_drive@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | 5Y | 473 | +80.8 | +0.171 ±0.122 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | base | 10Y | 1032 | +77.5 | +0.075 ±0.067 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | flip | 5Y | 473 | -41.0 | -0.087 ±0.119 |  |
| us_index_preopen_high_opening_drive@v1 | flip | 10Y | 1032 | -139.8 | -0.135 ±0.066 |  |
| us_index_preopen_high_opening_drive@v1 | anytime | 5Y | 1290 | +92.4 | +0.072 ±0.074 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | anytime | 10Y | 2579 | +57.1 | +0.022 ±0.044 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | 5Y | 473 | +0.171 | -0.087 | +0.042 | +0.146 | 0.018 | beats the placebo |
| us_index_preopen_high_opening_drive@v1 | 10Y | 1032 | +0.075 | -0.135 | -0.030 | +0.025 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 (timing) | 5Y | 473 | 1290 | +0.174 | +0.073 | +0.072 | +0.172 | 0.049 | beats any moment |
| us_index_preopen_high_opening_drive@v1 (timing) | 10Y | 1032 | 2579 | +0.077 | +0.024 | +0.021 | +0.076 | 0.049 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 5Y | 473 | +80.8 | +0.171 ±0.122 | 1.277 | 11.1 |  |
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 10Y | 1032 | +77.5 | +0.075 ±0.067 | 1.155 | 29.5 |  |
| us_index_preopen_high_opening_drive@v1 | flip | NAS100 | M15 | 5Y | 473 | -41.0 | -0.087 ±0.119 | 0.878 | 74.8 |  |
| us_index_preopen_high_opening_drive@v1 | flip | NAS100 | M15 | 10Y | 1032 | -139.8 | -0.135 ±0.066 | 0.766 | 147.6 |  |
| us_index_preopen_high_opening_drive@v1 | anytime | NAS100 | M15 | 5Y | 1290 | +92.4 | +0.072 ±0.074 | 1.108 | 30.6 |  |
| us_index_preopen_high_opening_drive@v1 | anytime | NAS100 | M15 | 10Y | 2579 | +57.1 | +0.022 ±0.044 | 1.042 | 80.2 |  |
