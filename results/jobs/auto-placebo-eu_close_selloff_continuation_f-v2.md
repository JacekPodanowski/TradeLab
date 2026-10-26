# JOB auto-placebo-eu_close_selloff_continuation_f-v2 | placebo | eu_close_selloff_continuation_f@v2 | 2026-10-25 07:26 UTC | 12 runs in 66s
Q: Does eu_close_selloff_continuation_f@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | base | 5Y | 516 | +22.5 | +0.044 ±0.083 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | base | 10Y | 881 | +53.4 | +0.061 ±0.067 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | flip | 5Y | 521 | -88.9 | -0.171 ±0.077 |  |
| eu_close_selloff_continuation_f@v2 | flip | 10Y | 892 | -155.5 | -0.174 ±0.060 |  |
| eu_close_selloff_continuation_f@v2 | anytime | 5Y | 10554 | -1021.2 | -0.097 ±0.019 |  |
| eu_close_selloff_continuation_f@v2 | anytime | 10Y | 21521 | -3704.3 | -0.172 ±0.013 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | 5Y | 514 (2 + 7 unpaired) | +0.048 | -0.161 | -0.056 | +0.017 | 0.011 | beats the placebo |
| eu_close_selloff_continuation_f@v2 | 10Y | 877 (4 + 15 unpaired) | +0.066 | -0.164 | -0.049 | +0.008 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 (timing) | 5Y | 516 | 10554 | +0.044 | -0.097 | -0.089 | -0.005 | 0.004 | beats any moment |
| eu_close_selloff_continuation_f@v2 (timing) | 10Y | 881 | 21521 | +0.061 | -0.172 | -0.162 | -0.098 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | base | NAS100 | M15 | 5Y | 309 | +15.4 | +0.050 ±0.105 | 1.108 | 15.1 |  |
| eu_close_selloff_continuation_f@v2 | base | NAS100 | M15 | 10Y | 527 | +38.2 | +0.072 ±0.084 | 1.152 | 15.1 |  |
| eu_close_selloff_continuation_f@v2 | base | US500 | M15 | 5Y | 207 | +7.1 | +0.034 ±0.137 | 1.066 | 12.6 |  |
| eu_close_selloff_continuation_f@v2 | base | US500 | M15 | 10Y | 354 | +15.2 | +0.043 ±0.109 | 1.08 | 15.6 |  |
| eu_close_selloff_continuation_f@v2 | flip | NAS100 | M15 | 5Y | 313 | -47.0 | -0.150 ±0.099 | 0.726 | 49.3 |  |
| eu_close_selloff_continuation_f@v2 | flip | NAS100 | M15 | 10Y | 537 | -84.2 | -0.157 ±0.076 | 0.722 | 86.6 |  |
| eu_close_selloff_continuation_f@v2 | flip | US500 | M15 | 5Y | 208 | -41.9 | -0.202 ±0.124 | 0.66 | 43.1 |  |
| eu_close_selloff_continuation_f@v2 | flip | US500 | M15 | 10Y | 355 | -71.3 | -0.201 ±0.096 | 0.669 | 77.4 |  |
| eu_close_selloff_continuation_f@v2 | anytime | NAS100 | M15 | 5Y | 5315 | -324.6 | -0.061 ±0.027 | 0.892 | 342.6 |  |
| eu_close_selloff_continuation_f@v2 | anytime | NAS100 | M15 | 10Y | 10857 | -1398.9 | -0.129 ±0.019 | 0.787 | 1416.9 |  |
| eu_close_selloff_continuation_f@v2 | anytime | US500 | M15 | 5Y | 5239 | -696.6 | -0.133 ±0.027 | 0.78 | 708.5 |  |
| eu_close_selloff_continuation_f@v2 | anytime | US500 | M15 | 10Y | 10664 | -2305.4 | -0.216 ±0.019 | 0.667 | 2317.3 |  |
