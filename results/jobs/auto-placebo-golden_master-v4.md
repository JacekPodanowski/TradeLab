# JOB auto-placebo-golden_master-v4 | placebo | golden_master@v4 | 2026-10-11 21:49 UTC | 6 runs in 40s
Q: Does golden_master@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v4 | base | 5Y | 231 | +50.8 | +0.220 ±0.177 | screen ✓ |
| golden_master@v4 | base | 10Y | 436 | +26.7 | +0.061 ±0.124 |  |
| golden_master@v4 | flip | 5Y | 194 | -21.6 | -0.111 ±0.175 |  |
| golden_master@v4 | flip | 10Y | 368 | -48.1 | -0.131 ±0.125 |  |
| golden_master@v4 | anytime | 5Y | 3409 | -517.7 | -0.152 ±0.043 |  |
| golden_master@v4 | anytime | 10Y | 6825 | -1407.6 | -0.206 ±0.030 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v4 | 5Y | 188 (43 + 6 unpaired) | +0.167 | -0.082 | +0.045 | +0.199 | 0.099 | no better than a random direction |
| golden_master@v4 | 10Y | 357 (79 + 11 unpaired) | +0.034 | -0.111 | -0.040 | +0.073 | 0.147 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v4 (timing) | 5Y | 231 | 3409 | +0.220 | -0.152 | -0.154 | +0.009 | 0.001 | beats any moment |
| golden_master@v4 (timing) | 10Y | 436 | 6825 | +0.061 | -0.206 | -0.207 | -0.087 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v4 | base | XAUUSD | H1 | 5Y | 231 | +50.8 | +0.220 ±0.177 | 1.371 | 12.1 |  |
| golden_master@v4 | base | XAUUSD | H1 | 10Y | 436 | +26.7 | +0.061 ±0.124 | 1.095 | 48.5 |  |
| golden_master@v4 | flip | XAUUSD | H1 | 5Y | 194 | -21.6 | -0.111 ±0.175 | 0.833 | 37.1 |  |
| golden_master@v4 | flip | XAUUSD | H1 | 10Y | 368 | -48.1 | -0.131 ±0.125 | 0.806 | 62.1 |  |
| golden_master@v4 | anytime | XAUUSD | H1 | 5Y | 3409 | -517.7 | -0.152 ±0.043 | 0.799 | 566.0 |  |
| golden_master@v4 | anytime | XAUUSD | H1 | 10Y | 6825 | -1407.6 | -0.206 ±0.030 | 0.735 | 1463.3 |  |
