# JOB auto-placebo-golden_master-v1 | placebo | golden_master@v1 | 2026-10-10 19:41 UTC | 6 runs in 26s
Q: Does golden_master@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v1 | base | 5Y | 228 | +47.4 | +0.208 ±0.182 | screen ✓ |
| golden_master@v1 | base | 10Y | 429 | +26.3 | +0.061 ±0.128 |  |
| golden_master@v1 | flip | 5Y | 191 | -26.1 | -0.137 ±0.183 |  |
| golden_master@v1 | flip | 10Y | 363 | -57.7 | -0.159 ±0.131 |  |
| golden_master@v1 | anytime | 5Y | 3114 | -421.1 | -0.135 ±0.047 |  |
| golden_master@v1 | anytime | 10Y | 6350 | -1223.4 | -0.193 ±0.032 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v1 | 5Y | 181 (47 + 10 unpaired) | +0.165 | -0.144 | +0.012 | +0.175 | 0.061 | no better than a random direction |
| golden_master@v1 | 10Y | 344 (85 + 19 unpaired) | +0.027 | -0.157 | -0.062 | +0.045 | 0.093 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v1 (timing) | 5Y | 228 | 3114 | +0.208 | -0.135 | -0.137 | +0.032 | 0.002 | beats any moment |
| golden_master@v1 (timing) | 10Y | 429 | 6350 | +0.061 | -0.193 | -0.195 | -0.075 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v1 | base | XAUUSD | H1 | 5Y | 228 | +47.4 | +0.208 ±0.182 | 1.332 | 11.7 |  |
| golden_master@v1 | base | XAUUSD | H1 | 10Y | 429 | +26.3 | +0.061 ±0.128 | 1.091 | 47.3 |  |
| golden_master@v1 | flip | XAUUSD | H1 | 5Y | 191 | -26.1 | -0.137 ±0.183 | 0.813 | 39.4 |  |
| golden_master@v1 | flip | XAUUSD | H1 | 10Y | 363 | -57.7 | -0.159 ±0.131 | 0.784 | 71.6 |  |
| golden_master@v1 | anytime | XAUUSD | H1 | 5Y | 3114 | -421.1 | -0.135 ±0.047 | 0.827 | 467.8 |  |
| golden_master@v1 | anytime | XAUUSD | H1 | 10Y | 6350 | -1223.4 | -0.193 ±0.032 | 0.76 | 1280.4 |  |
