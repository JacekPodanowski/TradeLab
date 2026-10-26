# JOB auto-placebo-eu_close_selloff_continuation_f-v3 | placebo | eu_close_selloff_continuation_f@v3 | 2026-10-26 19:18 UTC | 12 runs in 70s
Q: Does eu_close_selloff_continuation_f@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v3 | base | 5Y | 192 | +30.9 | +0.161 ±0.142 | screen ✓ |
| eu_close_selloff_continuation_f@v3 | base | 10Y | 334 | +64.5 | +0.193 ±0.109 | screen ✓ |
| eu_close_selloff_continuation_f@v3 | flip | 5Y | 195 | -48.9 | -0.251 ±0.124 |  |
| eu_close_selloff_continuation_f@v3 | flip | 10Y | 344 | -87.8 | -0.255 ±0.094 |  |
| eu_close_selloff_continuation_f@v3 | anytime | 5Y | 10554 | -1021.2 | -0.097 ±0.019 |  |
| eu_close_selloff_continuation_f@v3 | anytime | 10Y | 21521 | -3704.3 | -0.172 ±0.013 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v3 | 5Y | 192 (0 + 3 unpaired) | +0.161 | -0.239 | -0.041 | +0.077 | 0.003 | beats the placebo |
| eu_close_selloff_continuation_f@v3 | 10Y | 334 (0 + 10 unpaired) | +0.193 | -0.253 | -0.030 | +0.067 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v3 (timing) | 5Y | 192 | 10554 | +0.161 | -0.097 | -0.086 | +0.056 | 0.003 | beats any moment |
| eu_close_selloff_continuation_f@v3 (timing) | 10Y | 334 | 21521 | +0.193 | -0.172 | -0.157 | -0.048 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v3 | base | NAS100 | M15 | 5Y | 136 | +22.7 | +0.167 ±0.166 | 1.381 | 7.2 |  |
| eu_close_selloff_continuation_f@v3 | base | NAS100 | M15 | 10Y | 227 | +42.9 | +0.189 ±0.131 | 1.429 | 9.5 |  |
| eu_close_selloff_continuation_f@v3 | base | US500 | M15 | 5Y | 56 | +8.1 | +0.145 ±0.274 | 1.305 | 7.2 | n<100 |
| eu_close_selloff_continuation_f@v3 | base | US500 | M15 | 10Y | 107 | +21.7 | +0.202 ±0.198 | 1.445 | 7.2 |  |
| eu_close_selloff_continuation_f@v3 | flip | NAS100 | M15 | 5Y | 139 | -35.7 | -0.257 ±0.146 | 0.582 | 36.1 |  |
| eu_close_selloff_continuation_f@v3 | flip | NAS100 | M15 | 10Y | 235 | -57.8 | -0.246 ±0.112 | 0.595 | 61.0 |  |
| eu_close_selloff_continuation_f@v3 | flip | US500 | M15 | 5Y | 56 | -13.2 | -0.236 ±0.234 | 0.606 | 15.0 | n<100 |
| eu_close_selloff_continuation_f@v3 | flip | US500 | M15 | 10Y | 109 | -30.1 | -0.276 ±0.175 | 0.582 | 32.0 |  |
| eu_close_selloff_continuation_f@v3 | anytime | NAS100 | M15 | 5Y | 5315 | -324.6 | -0.061 ±0.027 | 0.892 | 342.6 |  |
| eu_close_selloff_continuation_f@v3 | anytime | NAS100 | M15 | 10Y | 10857 | -1398.9 | -0.129 ±0.019 | 0.787 | 1416.9 |  |
| eu_close_selloff_continuation_f@v3 | anytime | US500 | M15 | 5Y | 5239 | -696.6 | -0.133 ±0.027 | 0.78 | 708.5 |  |
| eu_close_selloff_continuation_f@v3 | anytime | US500 | M15 | 10Y | 10664 | -2305.4 | -0.216 ±0.019 | 0.667 | 2317.3 |  |
