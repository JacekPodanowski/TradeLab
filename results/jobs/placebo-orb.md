# JOB placebo-orb | placebo | index_orb@v1, nas100_orb_retrace@v1 | 2026-10-06 10:34 UTC | 8 runs in 884s
Q: Does index_orb's (and nas100_orb_retrace's) direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base | 5Y | 868 | +125.2 | +0.144 ±0.122 | screen ✓ |
| index_orb@v1 | base | 10Y | 1687 | +252.5 | +0.150 ±0.090 | screen ✓ |
| index_orb@v1 | flip | 5Y | 866 | -81.8 | -0.095 ±0.111 |  |
| index_orb@v1 | flip | 10Y | 1684 | -293.5 | -0.174 ±0.078 |  |
| nas100_orb_retrace@v1 | base | 5Y | 354 | +3.2 | +0.009 ±0.177 |  |
| nas100_orb_retrace@v1 | base | 10Y | 701 | -74.7 | -0.107 ±0.124 |  |
| nas100_orb_retrace@v1 | flip | 5Y | 366 | -26.8 | -0.073 ±0.064 |  |
| nas100_orb_retrace@v1 | flip | 10Y | 743 | -33.5 | -0.045 ±0.044 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | 5Y | 866 (2 + 0 unpaired) | +0.147 | -0.095 | +0.027 | +0.120 | 0.018 | beats the placebo |
| index_orb@v1 | 10Y | 1683 (4 + 1 unpaired) | +0.151 | -0.174 | -0.012 | +0.052 | 0.001 | beats the placebo |
| nas100_orb_retrace@v1 | 5Y | 308 (46 + 58 unpaired) | +0.056 | -0.070 | -0.006 | +0.111 | 0.203 | no better than a random direction |
| nas100_orb_retrace@v1 | 10Y | 518 (183 + 225 unpaired) | -0.097 | -0.036 | -0.065 | +0.021 | 0.722 | no better than a random direction; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base | NAS100 | M5 | 5Y | 868 | +125.2 | +0.144 ±0.122 | 1.201 | 26.1 |  |
| index_orb@v1 | base | NAS100 | M5 | 10Y | 1687 | +252.5 | +0.150 ±0.090 | 1.206 | 47.2 |  |
| index_orb@v1 | flip | NAS100 | M5 | 5Y | 866 | -81.8 | -0.095 ±0.111 | 0.877 | 125.0 |  |
| index_orb@v1 | flip | NAS100 | M5 | 10Y | 1684 | -293.5 | -0.174 ±0.078 | 0.781 | 301.6 |  |
| nas100_orb_retrace@v1 | base | NAS100 | M5 | 5Y | 354 | +3.2 | +0.009 ±0.177 | 1.012 | 29.0 |  |
| nas100_orb_retrace@v1 | base | NAS100 | M5 | 10Y | 701 | -74.7 | -0.107 ±0.124 | 0.865 | 112.8 |  |
| nas100_orb_retrace@v1 | flip | NAS100 | M5 | 5Y | 366 | -26.8 | -0.073 ±0.064 | 0.788 | 31.8 |  |
| nas100_orb_retrace@v1 | flip | NAS100 | M5 | 10Y | 743 | -33.5 | -0.045 ±0.044 | 0.858 | 38.5 |  |
