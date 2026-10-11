# JOB auto-placebo-golden_master-v2 | placebo | golden_master@v2 | 2026-10-11 17:25 UTC | 6 runs in 301s
Q: Does golden_master@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v2 | base | 5Y | 195 | +49.4 | +0.253 ±0.201 | screen ✓ |
| golden_master@v2 | base | 10Y | 369 | +38.1 | +0.103 ±0.142 | screen ✓ |
| golden_master@v2 | flip | 5Y | 164 | -28.5 | -0.174 ±0.191 |  |
| golden_master@v2 | flip | 10Y | 311 | -51.9 | -0.167 ±0.141 |  |
| golden_master@v2 | anytime | 5Y | 3114 | -421.1 | -0.135 ±0.047 |  |
| golden_master@v2 | anytime | 10Y | 6350 | -1223.4 | -0.193 ±0.032 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v2 | 5Y | 155 (40 + 9 unpaired) | +0.211 | -0.151 | +0.030 | +0.209 | 0.049 | beats the placebo |
| golden_master@v2 | 10Y | 295 (74 + 16 unpaired) | +0.067 | -0.144 | -0.040 | +0.088 | 0.091 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v2 (timing) | 5Y | 195 | 3114 | +0.253 | -0.135 | -0.137 | +0.051 | 0.001 | beats any moment |
| golden_master@v2 (timing) | 10Y | 369 | 6350 | +0.103 | -0.193 | -0.195 | -0.062 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v2 | base | XAUUSD | H1 | 5Y | 195 | +49.4 | +0.253 ±0.201 | 1.404 | 11.7 |  |
| golden_master@v2 | base | XAUUSD | H1 | 10Y | 369 | +38.1 | +0.103 ±0.142 | 1.153 | 34.4 |  |
| golden_master@v2 | flip | XAUUSD | H1 | 5Y | 164 | -28.5 | -0.174 ±0.191 | 0.764 | 38.6 |  |
| golden_master@v2 | flip | XAUUSD | H1 | 10Y | 311 | -51.9 | -0.167 ±0.141 | 0.775 | 65.7 |  |
| golden_master@v2 | anytime | XAUUSD | H1 | 5Y | 3114 | -421.1 | -0.135 ±0.047 | 0.827 | 467.8 |  |
| golden_master@v2 | anytime | XAUUSD | H1 | 10Y | 6350 | -1223.4 | -0.193 ±0.032 | 0.76 | 1280.4 |  |
