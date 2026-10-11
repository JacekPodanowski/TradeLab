# JOB auto-placebo-index_orb-v3 | placebo | index_orb@v3 | 2026-10-11 17:26 UTC | 8 runs in 368s
Q: Does index_orb@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v3 | base | 5Y | 860 | +123.0 | +0.143 ±0.119 | screen ✓ |
| index_orb@v3 | base | 10Y | 1675 | +238.1 | +0.142 ±0.088 | screen ✓ |
| index_orb@v3 | flip | 5Y | 858 | -73.0 | -0.085 ±0.110 |  |
| index_orb@v3 | flip | 10Y | 1672 | -266.4 | -0.159 ±0.078 |  |
| index_orb@v3 | anytime_long | 5Y | 783 | +60.9 | +0.078 ±0.144 | screen ✓ |
| index_orb@v3 | anytime_long | 10Y | 1545 | -58.2 | -0.038 ±0.094 |  |
| index_orb@v3 | anytime_short | 5Y | 777 | -46.8 | -0.060 ±0.148 |  |
| index_orb@v3 | anytime_short | 10Y | 1465 | -127.0 | -0.087 ±0.108 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v3 | 5Y | 858 (2 + 0 unpaired) | +0.146 | -0.085 | +0.028 | +0.122 | 0.018 | beats the placebo |
| index_orb@v3 | 10Y | 1671 (4 + 1 unpaired) | +0.143 | -0.159 | -0.007 | +0.059 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| index_orb@v3 (timing) | 5Y | 860 | 1560 | +0.143 | +0.009 | +0.010 | +0.098 | 0.008 | beats any moment |
| index_orb@v3 (timing) | 10Y | 1675 | 3010 | +0.142 | -0.061 | -0.061 | +0.003 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v3 | base | NAS100 | M5 | 5Y | 860 | +123.0 | +0.143 ±0.119 | 1.201 | 25.7 |  |
| index_orb@v3 | base | NAS100 | M5 | 10Y | 1675 | +238.1 | +0.142 ±0.088 | 1.198 | 48.7 |  |
| index_orb@v3 | flip | NAS100 | M5 | 5Y | 858 | -73.0 | -0.085 ±0.110 | 0.888 | 118.1 |  |
| index_orb@v3 | flip | NAS100 | M5 | 10Y | 1672 | -266.4 | -0.159 ±0.078 | 0.797 | 273.0 |  |
| index_orb@v3 | anytime_long | NAS100 | M5 | 5Y | 783 | +60.9 | +0.078 ±0.144 | 1.097 | 41.1 |  |
| index_orb@v3 | anytime_long | NAS100 | M5 | 10Y | 1545 | -58.2 | -0.038 ±0.094 | 0.954 | 127.0 |  |
| index_orb@v3 | anytime_short | NAS100 | M5 | 5Y | 777 | -46.8 | -0.060 ±0.148 | 0.928 | 97.4 |  |
| index_orb@v3 | anytime_short | NAS100 | M5 | 10Y | 1465 | -127.0 | -0.087 ±0.108 | 0.899 | 162.3 |  |
