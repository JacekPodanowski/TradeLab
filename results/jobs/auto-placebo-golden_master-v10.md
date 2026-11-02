# JOB auto-placebo-golden_master-v10 | placebo | golden_master@v10 | 2026-11-02 08:18 UTC | 6 runs in 0s
Q: Does golden_master@v10's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 0 | +0.0 | - | n<100 |
| golden_master@v10 | base | 10Y | 0 | +0.0 | - | n<100 |
| golden_master@v10 | flip | 5Y | 0 | +0.0 | - | n<100 |
| golden_master@v10 | flip | 10Y | 0 | +0.0 | - | n<100 |
| golden_master@v10 | anytime | 5Y | 0 | +0.0 | - | n<100 |
| golden_master@v10 | anytime | 10Y | 0 | +0.0 | - | n<100 |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | 5Y | 0 | - | - | - | - | - | no trades to pair |
| golden_master@v10 | 10Y | 0 | - | - | - | - | - | no trades to pair |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 (timing) | 5Y | 0 | 0 | - | - | - | - | - | no trades to compare |
| golden_master@v10 (timing) | 10Y | 0 | 0 | - | - | - | - | - | no trades to compare |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAUUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| golden_master@v10 | flip | XAUUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| golden_master@v10 | flip | XAUUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| golden_master@v10 | anytime | XAUUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| golden_master@v10 | anytime | XAUUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
