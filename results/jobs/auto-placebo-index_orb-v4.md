# JOB auto-placebo-index_orb-v4 | placebo | index_orb@v4 | 2026-10-13 00:33 UTC | 8 runs in 66s
Q: Does index_orb@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v4 | base | 5Y | 860 | +128.6 | +0.150 ±0.120 | screen ✓ |
| index_orb@v4 | base | 10Y | 1676 | +256.6 | +0.153 ±0.089 | screen ✓ |
| index_orb@v4 | flip | 5Y | 858 | -102.1 | -0.119 ±0.109 |  |
| index_orb@v4 | flip | 10Y | 1673 | -300.8 | -0.180 ±0.077 |  |
| index_orb@v4 | anytime_long | 5Y | 736 | +24.1 | +0.033 ±0.140 |  |
| index_orb@v4 | anytime_long | 10Y | 1466 | -81.9 | -0.056 ±0.093 |  |
| index_orb@v4 | anytime_short | 5Y | 733 | -47.7 | -0.065 ±0.148 |  |
| index_orb@v4 | anytime_short | 10Y | 1398 | -153.9 | -0.110 ±0.106 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v4 | 5Y | 858 (2 + 0 unpaired) | +0.152 | -0.119 | +0.014 | +0.110 | 0.008 | beats the placebo |
| index_orb@v4 | 10Y | 1672 (4 + 1 unpaired) | +0.154 | -0.179 | -0.012 | +0.053 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| index_orb@v4 (timing) | 5Y | 860 | 1469 | +0.150 | -0.016 | -0.015 | +0.072 | 0.001 | beats any moment |
| index_orb@v4 (timing) | 10Y | 1676 | 2864 | +0.153 | -0.082 | -0.083 | -0.023 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v4 | base | NAS100 | M5 | 5Y | 860 | +128.6 | +0.150 ±0.120 | 1.217 | 24.9 |  |
| index_orb@v4 | base | NAS100 | M5 | 10Y | 1676 | +256.6 | +0.153 ±0.089 | 1.218 | 45.4 |  |
| index_orb@v4 | flip | NAS100 | M5 | 5Y | 858 | -102.1 | -0.119 ±0.109 | 0.843 | 123.7 |  |
| index_orb@v4 | flip | NAS100 | M5 | 10Y | 1673 | -300.8 | -0.180 ±0.077 | 0.769 | 303.8 |  |
| index_orb@v4 | anytime_long | NAS100 | M5 | 5Y | 736 | +24.1 | +0.033 ±0.140 | 1.043 | 45.6 |  |
| index_orb@v4 | anytime_long | NAS100 | M5 | 10Y | 1466 | -81.9 | -0.056 ±0.093 | 0.929 | 111.1 |  |
| index_orb@v4 | anytime_short | NAS100 | M5 | 5Y | 733 | -47.7 | -0.065 ±0.148 | 0.919 | 92.1 |  |
| index_orb@v4 | anytime_short | NAS100 | M5 | 10Y | 1398 | -153.9 | -0.110 ±0.106 | 0.867 | 187.7 |  |
