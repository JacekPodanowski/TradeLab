# JOB auto-placebo-golden_master-v5 | placebo | golden_master@v5 | 2026-10-12 12:57 UTC | 6 runs in 29s
Q: Does golden_master@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v5 | base | 5Y | 232 | +37.1 | +0.160 ±0.170 | screen ✓ |
| golden_master@v5 | base | 10Y | 437 | +11.0 | +0.025 ±0.121 |  |
| golden_master@v5 | flip | 5Y | 198 | -17.7 | -0.090 ±0.172 |  |
| golden_master@v5 | flip | 10Y | 374 | -38.1 | -0.102 ±0.124 |  |
| golden_master@v5 | anytime | 5Y | 3611 | -565.4 | -0.157 ±0.042 |  |
| golden_master@v5 | anytime | 10Y | 7142 | -1496.0 | -0.209 ±0.029 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v5 | 5Y | 193 (39 + 5 unpaired) | +0.086 | -0.065 | +0.006 | +0.157 | 0.199 | no better than a random direction |
| golden_master@v5 | 10Y | 364 (73 + 10 unpaired) | +0.002 | -0.084 | -0.041 | +0.063 | 0.263 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v5 (timing) | 5Y | 232 | 3611 | +0.160 | -0.157 | -0.155 | +0.004 | 0.002 | beats any moment |
| golden_master@v5 (timing) | 10Y | 437 | 7142 | +0.025 | -0.209 | -0.210 | -0.091 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v5 | base | XAUUSD | H1 | 5Y | 232 | +37.1 | +0.160 ±0.170 | 1.269 | 13.8 |  |
| golden_master@v5 | base | XAUUSD | H1 | 10Y | 437 | +11.0 | +0.025 ±0.121 | 1.039 | 50.3 |  |
| golden_master@v5 | flip | XAUUSD | H1 | 5Y | 198 | -17.7 | -0.090 ±0.172 | 0.865 | 34.5 |  |
| golden_master@v5 | flip | XAUUSD | H1 | 10Y | 374 | -38.1 | -0.102 ±0.124 | 0.848 | 53.2 |  |
| golden_master@v5 | anytime | XAUUSD | H1 | 5Y | 3611 | -565.4 | -0.157 ±0.042 | 0.793 | 604.4 |  |
| golden_master@v5 | anytime | XAUUSD | H1 | 10Y | 7142 | -1496.0 | -0.209 ±0.029 | 0.731 | 1543.5 |  |
