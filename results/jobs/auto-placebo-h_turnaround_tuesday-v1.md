# JOB auto-placebo-h_turnaround_tuesday-v1 | placebo | h_turnaround_tuesday@v1 | 2026-10-26 19:23 UTC | 12 runs in 23s
Q: Does h_turnaround_tuesday@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | 5Y | 171 | +17.6 | +0.103 ±0.068 | screen ✓ |
| h_turnaround_tuesday@v1 | base | 10Y | 350 | +23.1 | +0.066 ±0.048 | screen ✓ |
| h_turnaround_tuesday@v1 | flip | 5Y | 171 | -36.8 | -0.215 ±0.055 |  |
| h_turnaround_tuesday@v1 | flip | 10Y | 350 | -66.0 | -0.189 ±0.051 |  |
| h_turnaround_tuesday@v1 | anytime | 5Y | 1365 | -8.7 | -0.006 ±0.024 |  |
| h_turnaround_tuesday@v1 | anytime | 10Y | 2761 | -67.3 | -0.024 ±0.016 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | 5Y | 171 | +0.103 | -0.215 | -0.055 | +0.010 | 0.001 | beats the placebo |
| h_turnaround_tuesday@v1 | 10Y | 350 | +0.066 | -0.189 | -0.062 | -0.014 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 (timing) | 5Y | 171 | 1365 | +0.103 | -0.006 | -0.006 | +0.055 | 0.004 | beats any moment |
| h_turnaround_tuesday@v1 (timing) | 10Y | 350 | 2761 | +0.066 | -0.024 | -0.025 | +0.016 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | NAS100 | H4 | 5Y | 85 | +11.0 | +0.129 ±0.096 | 1.836 | 2.6 | n<100 |
| h_turnaround_tuesday@v1 | base | NAS100 | H4 | 10Y | 172 | +16.0 | +0.093 ±0.069 | 1.525 | 3.2 |  |
| h_turnaround_tuesday@v1 | base | US500 | H4 | 5Y | 86 | +6.6 | +0.077 ±0.097 | 1.433 | 2.8 | n<100 |
| h_turnaround_tuesday@v1 | base | US500 | H4 | 10Y | 178 | +7.1 | +0.040 ±0.067 | 1.209 | 5.9 |  |
| h_turnaround_tuesday@v1 | flip | NAS100 | H4 | 5Y | 85 | -16.3 | -0.191 ±0.087 | 0.379 | 16.9 | n<100 |
| h_turnaround_tuesday@v1 | flip | NAS100 | H4 | 10Y | 172 | -32.9 | -0.192 ±0.069 | 0.419 | 32.9 |  |
| h_turnaround_tuesday@v1 | flip | US500 | H4 | 5Y | 86 | -20.5 | -0.239 ±0.068 | 0.253 | 20.9 | n<100 |
| h_turnaround_tuesday@v1 | flip | US500 | H4 | 10Y | 178 | -33.1 | -0.186 ±0.074 | 0.434 | 33.1 |  |
| h_turnaround_tuesday@v1 | anytime | NAS100 | H4 | 5Y | 681 | +9.5 | +0.014 ±0.035 | 1.077 | 16.1 |  |
| h_turnaround_tuesday@v1 | anytime | NAS100 | H4 | 10Y | 1393 | -8.4 | -0.006 ±0.023 | 0.966 | 30.8 |  |
| h_turnaround_tuesday@v1 | anytime | US500 | H4 | 5Y | 684 | -18.3 | -0.027 ±0.032 | 0.86 | 22.2 |  |
| h_turnaround_tuesday@v1 | anytime | US500 | H4 | 10Y | 1368 | -58.9 | -0.043 ±0.021 | 0.769 | 61.5 |  |
