# JOB auto-placebo-eu_close_selloff_continuation_f-v1 | placebo | eu_close_selloff_continuation_f@v1 | 2026-10-26 19:13 UTC | 12 runs in 60s
Q: Does eu_close_selloff_continuation_f@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | base | 5Y | 183 | +23.4 | +0.128 ±0.145 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | base | 10Y | 313 | +64.5 | +0.206 ±0.114 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | flip | 5Y | 186 | -44.5 | -0.239 ±0.127 |  |
| eu_close_selloff_continuation_f@v1 | flip | 10Y | 320 | -90.8 | -0.284 ±0.097 |  |
| eu_close_selloff_continuation_f@v1 | anytime | 5Y | 10554 | -1021.2 | -0.097 ±0.019 |  |
| eu_close_selloff_continuation_f@v1 | anytime | 10Y | 21521 | -3704.3 | -0.172 ±0.013 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | 5Y | 183 (0 + 3 unpaired) | +0.128 | -0.227 | -0.049 | +0.075 | 0.011 | beats the placebo |
| eu_close_selloff_continuation_f@v1 | 10Y | 313 (0 + 7 unpaired) | +0.206 | -0.277 | -0.037 | +0.063 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 (timing) | 5Y | 183 | 10554 | +0.128 | -0.097 | -0.085 | +0.061 | 0.011 | beats any moment |
| eu_close_selloff_continuation_f@v1 (timing) | 10Y | 313 | 21521 | +0.206 | -0.172 | -0.157 | -0.047 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 5Y | 128 | +15.5 | +0.121 ±0.170 | 1.263 | 7.2 |  |
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 10Y | 211 | +41.2 | +0.195 ±0.137 | 1.442 | 7.5 |  |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 5Y | 55 | +8.0 | +0.145 ±0.279 | 1.298 | 7.2 | n<100 |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 10Y | 102 | +23.3 | +0.228 ±0.207 | 1.499 | 7.2 |  |
| eu_close_selloff_continuation_f@v1 | flip | NAS100 | M15 | 5Y | 131 | -32.3 | -0.247 ±0.151 | 0.595 | 33.4 |  |
| eu_close_selloff_continuation_f@v1 | flip | NAS100 | M15 | 10Y | 217 | -58.8 | -0.271 ±0.116 | 0.564 | 62.1 |  |
| eu_close_selloff_continuation_f@v1 | flip | US500 | M15 | 5Y | 55 | -12.2 | -0.221 ±0.237 | 0.625 | 14.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | flip | US500 | M15 | 10Y | 103 | -32.0 | -0.311 ±0.176 | 0.536 | 33.9 |  |
| eu_close_selloff_continuation_f@v1 | anytime | NAS100 | M15 | 5Y | 5315 | -324.6 | -0.061 ±0.027 | 0.892 | 342.6 |  |
| eu_close_selloff_continuation_f@v1 | anytime | NAS100 | M15 | 10Y | 10857 | -1398.9 | -0.129 ±0.019 | 0.787 | 1416.9 |  |
| eu_close_selloff_continuation_f@v1 | anytime | US500 | M15 | 5Y | 5239 | -696.6 | -0.133 ±0.027 | 0.78 | 708.5 |  |
| eu_close_selloff_continuation_f@v1 | anytime | US500 | M15 | 10Y | 10664 | -2305.4 | -0.216 ±0.019 | 0.667 | 2317.3 |  |
