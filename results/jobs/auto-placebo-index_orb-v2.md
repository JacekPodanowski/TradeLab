# JOB auto-placebo-index_orb-v2 | placebo | index_orb@v2 | 2026-10-15 23:21 UTC | 4 runs in 44s
Q: Does index_orb@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | flip | 5Y | 858 | -85.0 | -0.099 ±0.112 |  |
| index_orb@v2 | flip | 10Y | 1673 | -293.7 | -0.176 ±0.078 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | 5Y | 858 (2 + 0 unpaired) | +0.157 | -0.099 | +0.025 | +0.123 | 0.012 | beats the placebo |
| index_orb@v2 | 10Y | 1672 (4 + 1 unpaired) | +0.156 | -0.175 | -0.008 | +0.057 | 0.001 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | flip | NAS100 | M5 | 5Y | 858 | -85.0 | -0.099 ±0.112 | 0.872 | 129.3 |  |
| index_orb@v2 | flip | NAS100 | M5 | 10Y | 1673 | -293.7 | -0.176 ±0.078 | 0.779 | 301.8 |  |
