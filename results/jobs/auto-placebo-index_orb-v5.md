# JOB auto-placebo-index_orb-v5 | placebo | index_orb@v5 | 2026-10-18 06:59 UTC | 8 runs in 128s
Q: Does index_orb@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v5 | base | 5Y | 628 | +120.3 | +0.192 ±0.143 | screen ✓ |
| index_orb@v5 | base | 10Y | 1116 | +247.6 | +0.222 ±0.114 | screen ✓ |
| index_orb@v5 | flip | 5Y | 626 | -112.8 | -0.180 ±0.122 |  |
| index_orb@v5 | flip | 10Y | 1114 | -246.7 | -0.221 ±0.093 |  |
| index_orb@v5 | anytime_long | 5Y | 543 | +6.6 | +0.012 ±0.166 |  |
| index_orb@v5 | anytime_long | 10Y | 977 | -19.8 | -0.020 ±0.120 |  |
| index_orb@v5 | anytime_short | 5Y | 533 | +26.6 | +0.050 ±0.183 |  |
| index_orb@v5 | anytime_short | 10Y | 937 | -0.8 | -0.001 ±0.139 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v5 | 5Y | 626 (2 + 0 unpaired) | +0.195 | -0.180 | +0.004 | +0.112 | 0.004 | beats the placebo |
| index_orb@v5 | 10Y | 1113 (3 + 1 unpaired) | +0.223 | -0.221 | +0.002 | +0.086 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| index_orb@v5 (timing) | 5Y | 628 | 1076 | +0.174 | +0.077 | +0.076 | +0.154 | 0.018 | beats any moment |
| index_orb@v5 (timing) | 10Y | 1116 | 1914 | +0.206 | +0.090 | +0.090 | +0.157 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v5 | base | NAS100 | M5 | 5Y | 628 | +120.3 | +0.192 ±0.143 | 1.273 | 23.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 10Y | 1116 | +247.6 | +0.222 ±0.114 | 1.313 | 29.3 |  |
| index_orb@v5 | flip | NAS100 | M5 | 5Y | 626 | -112.8 | -0.180 ±0.122 | 0.769 | 137.1 |  |
| index_orb@v5 | flip | NAS100 | M5 | 10Y | 1114 | -246.7 | -0.221 ±0.093 | 0.724 | 255.8 |  |
| index_orb@v5 | anytime_long | NAS100 | M5 | 5Y | 543 | +6.6 | +0.012 ±0.166 | 1.015 | 56.6 |  |
| index_orb@v5 | anytime_long | NAS100 | M5 | 10Y | 977 | -19.8 | -0.020 ±0.120 | 0.975 | 56.6 |  |
| index_orb@v5 | anytime_short | NAS100 | M5 | 5Y | 533 | +26.6 | +0.050 ±0.183 | 1.062 | 36.0 |  |
| index_orb@v5 | anytime_short | NAS100 | M5 | 10Y | 937 | -0.8 | -0.001 ±0.139 | 0.999 | 65.9 |  |
