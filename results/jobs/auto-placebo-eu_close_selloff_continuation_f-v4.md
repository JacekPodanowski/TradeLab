# JOB auto-placebo-eu_close_selloff_continuation_f-v4 | placebo | eu_close_selloff_continuation_f@v4 | 2026-10-26 07:46 UTC | 16 runs in 82s
Q: Does eu_close_selloff_continuation_f@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | base | 5Y | 329 | +20.2 | +0.062 ±0.101 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | base | 10Y | 575 | +82.5 | +0.143 ±0.079 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | flip | 5Y | 332 | -46.0 | -0.139 ±0.098 |  |
| eu_close_selloff_continuation_f@v4 | flip | 10Y | 582 | -102.8 | -0.177 ±0.075 |  |
| eu_close_selloff_continuation_f@v4 | anytime_long | 5Y | 10299 | -568.4 | -0.055 ±0.019 |  |
| eu_close_selloff_continuation_f@v4 | anytime_long | 10Y | 20724 | -2169.8 | -0.105 ±0.013 |  |
| eu_close_selloff_continuation_f@v4 | anytime_short | 5Y | 10554 | -1021.2 | -0.097 ±0.019 |  |
| eu_close_selloff_continuation_f@v4 | anytime_short | 10Y | 21521 | -3704.3 | -0.172 ±0.013 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | 5Y | 329 (0 + 3 unpaired) | +0.061 | -0.131 | -0.035 | +0.060 | 0.048 | beats the placebo |
| eu_close_selloff_continuation_f@v4 | 10Y | 575 (0 + 7 unpaired) | +0.143 | -0.172 | -0.013 | +0.057 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 (timing) | 5Y | 329 | 20853 | +0.061 | -0.076 | -0.063 | +0.041 | 0.020 | beats any moment |
| eu_close_selloff_continuation_f@v4 (timing) | 10Y | 575 | 42245 | +0.143 | -0.139 | -0.125 | -0.043 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | base | NAS100 | M15 | 5Y | 235 | +9.3 | +0.039 ±0.117 | 1.086 | 9.9 |  |
| eu_close_selloff_continuation_f@v4 | base | NAS100 | M15 | 10Y | 400 | +47.1 | +0.118 ±0.094 | 1.265 | 9.9 |  |
| eu_close_selloff_continuation_f@v4 | base | US500 | M15 | 5Y | 94 | +11.0 | +0.117 ±0.196 | 1.259 | 7.7 | n<100 |
| eu_close_selloff_continuation_f@v4 | base | US500 | M15 | 10Y | 175 | +35.4 | +0.202 ±0.147 | 1.47 | 7.7 |  |
| eu_close_selloff_continuation_f@v4 | flip | NAS100 | M15 | 5Y | 238 | -31.1 | -0.131 ±0.116 | 0.758 | 32.1 |  |
| eu_close_selloff_continuation_f@v4 | flip | NAS100 | M15 | 10Y | 406 | -65.7 | -0.162 ±0.089 | 0.716 | 68.4 |  |
| eu_close_selloff_continuation_f@v4 | flip | US500 | M15 | 5Y | 94 | -14.9 | -0.158 ±0.183 | 0.715 | 16.3 | n<100 |
| eu_close_selloff_continuation_f@v4 | flip | US500 | M15 | 10Y | 176 | -37.1 | -0.211 ±0.139 | 0.66 | 38.5 |  |
| eu_close_selloff_continuation_f@v4 | anytime_long | NAS100 | M15 | 5Y | 5214 | -149.9 | -0.029 ±0.027 | 0.947 | 167.4 |  |
| eu_close_selloff_continuation_f@v4 | anytime_long | NAS100 | M15 | 10Y | 10525 | -706.3 | -0.067 ±0.019 | 0.881 | 713.5 |  |
| eu_close_selloff_continuation_f@v4 | anytime_long | US500 | M15 | 5Y | 5085 | -418.5 | -0.082 ±0.027 | 0.854 | 440.6 |  |
| eu_close_selloff_continuation_f@v4 | anytime_long | US500 | M15 | 10Y | 10199 | -1463.5 | -0.143 ±0.018 | 0.755 | 1471.3 |  |
| eu_close_selloff_continuation_f@v4 | anytime_short | NAS100 | M15 | 5Y | 5315 | -324.6 | -0.061 ±0.027 | 0.892 | 342.6 |  |
| eu_close_selloff_continuation_f@v4 | anytime_short | NAS100 | M15 | 10Y | 10857 | -1398.9 | -0.129 ±0.019 | 0.787 | 1416.9 |  |
| eu_close_selloff_continuation_f@v4 | anytime_short | US500 | M15 | 5Y | 5239 | -696.6 | -0.133 ±0.027 | 0.78 | 708.5 |  |
| eu_close_selloff_continuation_f@v4 | anytime_short | US500 | M15 | 10Y | 10664 | -2305.4 | -0.216 ±0.019 | 0.667 | 2317.3 |  |
