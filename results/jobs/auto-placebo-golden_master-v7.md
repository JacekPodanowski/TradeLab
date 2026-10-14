# JOB auto-placebo-golden_master-v7 | placebo | golden_master@v7 | 2026-10-14 00:37 UTC | 6 runs in 35s
Q: Does golden_master@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v7 | base | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | flip | 5Y | 186 | -44.0 | -0.236 ±0.172 |  |
| golden_master@v7 | flip | 10Y | 356 | -68.2 | -0.192 ±0.132 |  |
| golden_master@v7 | anytime | 5Y | 3339 | -538.4 | -0.161 ±0.049 |  |
| golden_master@v7 | anytime | 10Y | 6614 | -1401.5 | -0.212 ±0.034 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | 5Y | 179 (51 + 7 unpaired) | +0.251 | -0.206 | +0.026 | +0.196 | 0.017 | beats the placebo |
| golden_master@v7 | 10Y | 344 (91 + 12 unpaired) | +0.074 | -0.170 | -0.046 | +0.071 | 0.046 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 (timing) | 5Y | 230 | 3339 | +0.318 | -0.161 | -0.161 | +0.012 | 0.001 | beats any moment |
| golden_master@v7 (timing) | 10Y | 435 | 6614 | +0.102 | -0.212 | -0.215 | -0.080 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | flip | XAUUSD | H1 | 5Y | 186 | -44.0 | -0.236 ±0.172 | 0.649 | 52.0 |  |
| golden_master@v7 | flip | XAUUSD | H1 | 10Y | 356 | -68.2 | -0.192 ±0.132 | 0.72 | 79.8 |  |
| golden_master@v7 | anytime | XAUUSD | H1 | 5Y | 3339 | -538.4 | -0.161 ±0.049 | 0.793 | 588.3 |  |
| golden_master@v7 | anytime | XAUUSD | H1 | 10Y | 6614 | -1401.5 | -0.212 ±0.034 | 0.736 | 1452.1 |  |
