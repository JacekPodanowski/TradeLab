# JOB auto-placebo-eu_close_selloff_continuation_f-v5 | placebo | eu_close_selloff_continuation_f@v5 | 2026-10-26 19:21 UTC | 12 runs in 81s
Q: Does eu_close_selloff_continuation_f@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | base | 5Y | 140 | +31.0 | +0.221 ±0.166 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | base | 10Y | 237 | +59.3 | +0.250 ±0.131 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | flip | 5Y | 142 | -50.0 | -0.352 ±0.133 |  |
| eu_close_selloff_continuation_f@v5 | flip | 10Y | 242 | -79.4 | -0.328 ±0.108 |  |
| eu_close_selloff_continuation_f@v5 | anytime | 5Y | 10554 | -1021.2 | -0.097 ±0.019 |  |
| eu_close_selloff_continuation_f@v5 | anytime | 10Y | 21521 | -3704.3 | -0.172 ±0.013 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | 5Y | 140 (0 + 2 unpaired) | +0.221 | -0.343 | -0.063 | +0.084 | 0.001 | beats the placebo |
| eu_close_selloff_continuation_f@v5 | 10Y | 237 (0 + 5 unpaired) | +0.250 | -0.314 | -0.032 | +0.083 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 (timing) | 5Y | 140 | 10554 | +0.221 | -0.097 | -0.086 | +0.077 | 0.001 | beats any moment |
| eu_close_selloff_continuation_f@v5 (timing) | 10Y | 237 | 21521 | +0.250 | -0.172 | -0.158 | -0.030 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | base | NAS100 | M15 | 5Y | 95 | +20.1 | +0.211 ±0.196 | 1.505 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v5 | base | NAS100 | M15 | 10Y | 159 | +38.0 | +0.239 ±0.157 | 1.563 | 5.2 |  |
| eu_close_selloff_continuation_f@v5 | base | US500 | M15 | 5Y | 45 | +10.9 | +0.242 ±0.310 | 1.545 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | base | US500 | M15 | 10Y | 78 | +21.4 | +0.274 ±0.236 | 1.622 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | flip | NAS100 | M15 | 5Y | 97 | -38.9 | -0.402 ±0.156 | 0.399 | 39.2 | n<100 |
| eu_close_selloff_continuation_f@v5 | flip | NAS100 | M15 | 10Y | 163 | -56.1 | -0.344 ±0.126 | 0.469 | 59.3 |  |
| eu_close_selloff_continuation_f@v5 | flip | US500 | M15 | 5Y | 45 | -11.1 | -0.246 ±0.253 | 0.576 | 12.6 | n<100 |
| eu_close_selloff_continuation_f@v5 | flip | US500 | M15 | 10Y | 79 | -23.3 | -0.295 ±0.204 | 0.556 | 24.5 | n<100 |
| eu_close_selloff_continuation_f@v5 | anytime | NAS100 | M15 | 5Y | 5315 | -324.6 | -0.061 ±0.027 | 0.892 | 342.6 |  |
| eu_close_selloff_continuation_f@v5 | anytime | NAS100 | M15 | 10Y | 10857 | -1398.9 | -0.129 ±0.019 | 0.787 | 1416.9 |  |
| eu_close_selloff_continuation_f@v5 | anytime | US500 | M15 | 5Y | 5239 | -696.6 | -0.133 ±0.027 | 0.78 | 708.5 |  |
| eu_close_selloff_continuation_f@v5 | anytime | US500 | M15 | 10Y | 10664 | -2305.4 | -0.216 ±0.019 | 0.667 | 2317.3 |  |
