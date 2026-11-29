# JOB auto-placebo-xauusd_friday_drift_long-v1 | placebo | xauusd_friday_drift_long@v1 | 2026-11-08 04:00 UTC | 6 runs in 12s
Q: Does xauusd_friday_drift_long@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | 5Y | 253 | +53.9 | +0.213 ±0.259 | screen ✓ |
| xauusd_friday_drift_long@v1 | base | 10Y | 507 | +60.1 | +0.119 ±0.175 | screen ✓ |
| xauusd_friday_drift_long@v1 | flip | 5Y | 253 | -45.0 | -0.178 ±0.216 |  |
| xauusd_friday_drift_long@v1 | flip | 10Y | 507 | -84.2 | -0.166 ±0.152 |  |
| xauusd_friday_drift_long@v1 | anytime | 5Y | 253 | +53.9 | +0.213 ±0.259 | screen ✓ |
| xauusd_friday_drift_long@v1 | anytime | 10Y | 507 | +60.1 | +0.119 ±0.175 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | 5Y | 253 | +0.213 | -0.178 | +0.016 | +0.205 | 0.044 | beats the placebo |
| xauusd_friday_drift_long@v1 | 10Y | 507 | +0.119 | -0.166 | -0.023 | +0.101 | 0.034 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 (timing) | 5Y | 253 | 253 | +0.213 | +0.213 | +0.213 | +0.213 | 1.000 | not measurable: the anytime twin took the same trades (the entry is its time window) |
| xauusd_friday_drift_long@v1 (timing) | 10Y | 507 | 507 | +0.119 | +0.119 | +0.119 | +0.119 | 1.000 | not measurable: the anytime twin took the same trades (the entry is its time window) |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 5Y | 253 | +53.9 | +0.213 ±0.259 | 1.29 | 28.3 |  |
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +60.1 | +0.119 ±0.175 | 1.157 | 44.1 |  |
| xauusd_friday_drift_long@v1 | flip | XAUUSD | H1 | 5Y | 253 | -45.0 | -0.178 ±0.216 | 0.788 | 68.9 |  |
| xauusd_friday_drift_long@v1 | flip | XAUUSD | H1 | 10Y | 507 | -84.2 | -0.166 ±0.152 | 0.8 | 87.3 |  |
| xauusd_friday_drift_long@v1 | anytime | XAUUSD | H1 | 5Y | 253 | +53.9 | +0.213 ±0.259 | 1.29 | 28.3 |  |
| xauusd_friday_drift_long@v1 | anytime | XAUUSD | H1 | 10Y | 507 | +60.1 | +0.119 ±0.175 | 1.157 | 44.1 |  |
