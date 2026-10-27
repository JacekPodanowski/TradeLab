# JOB auto-placebo-eu_close_selloff_continuation_f-v6 | placebo | eu_close_selloff_continuation_f@v6 | 2026-10-27 07:38 UTC | 16 runs in 110s
Q: Does eu_close_selloff_continuation_f@v6's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | 5Y | 258 | +25.5 | +0.099 ±0.114 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | base | 10Y | 438 | +67.9 | +0.155 ±0.090 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | flip | 5Y | 260 | -51.7 | -0.199 ±0.108 |  |
| eu_close_selloff_continuation_f@v6 | flip | 10Y | 443 | -92.1 | -0.208 ±0.085 |  |
| eu_close_selloff_continuation_f@v6 | anytime_long | 5Y | 10299 | -568.4 | -0.055 ±0.019 |  |
| eu_close_selloff_continuation_f@v6 | anytime_long | 10Y | 20724 | -2169.8 | -0.105 ±0.013 |  |
| eu_close_selloff_continuation_f@v6 | anytime_short | 5Y | 10554 | -1021.2 | -0.097 ±0.019 |  |
| eu_close_selloff_continuation_f@v6 | anytime_short | 10Y | 21521 | -3704.3 | -0.172 ±0.013 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | 5Y | 258 (0 + 2 unpaired) | +0.099 | -0.193 | -0.045 | +0.055 | 0.016 | beats the placebo |
| eu_close_selloff_continuation_f@v6 | 10Y | 438 (0 + 5 unpaired) | +0.155 | -0.199 | -0.023 | +0.061 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 (timing) | 5Y | 258 | 20853 | +0.099 | -0.076 | -0.065 | +0.052 | 0.006 | beats any moment |
| eu_close_selloff_continuation_f@v6 (timing) | 10Y | 438 | 42245 | +0.155 | -0.139 | -0.125 | -0.034 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 5Y | 180 | +10.6 | +0.059 ±0.133 | 1.131 | 7.2 |  |
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 10Y | 306 | +36.0 | +0.118 ±0.106 | 1.269 | 8.8 |  |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 5Y | 78 | +14.9 | +0.191 ±0.215 | 1.456 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 10Y | 132 | +31.9 | +0.241 ±0.169 | 1.582 | 5.1 |  |
| eu_close_selloff_continuation_f@v6 | flip | NAS100 | M15 | 5Y | 182 | -35.8 | -0.196 ±0.129 | 0.655 | 38.7 |  |
| eu_close_selloff_continuation_f@v6 | flip | NAS100 | M15 | 10Y | 310 | -59.9 | -0.193 ±0.101 | 0.669 | 64.5 |  |
| eu_close_selloff_continuation_f@v6 | flip | US500 | M15 | 5Y | 78 | -16.0 | -0.205 ±0.198 | 0.642 | 17.7 | n<100 |
| eu_close_selloff_continuation_f@v6 | flip | US500 | M15 | 10Y | 133 | -32.2 | -0.242 ±0.158 | 0.618 | 33.7 |  |
| eu_close_selloff_continuation_f@v6 | anytime_long | NAS100 | M15 | 5Y | 5214 | -149.9 | -0.029 ±0.027 | 0.947 | 167.4 |  |
| eu_close_selloff_continuation_f@v6 | anytime_long | NAS100 | M15 | 10Y | 10525 | -706.3 | -0.067 ±0.019 | 0.881 | 713.5 |  |
| eu_close_selloff_continuation_f@v6 | anytime_long | US500 | M15 | 5Y | 5085 | -418.5 | -0.082 ±0.027 | 0.854 | 440.6 |  |
| eu_close_selloff_continuation_f@v6 | anytime_long | US500 | M15 | 10Y | 10199 | -1463.5 | -0.143 ±0.018 | 0.755 | 1471.3 |  |
| eu_close_selloff_continuation_f@v6 | anytime_short | NAS100 | M15 | 5Y | 5315 | -324.6 | -0.061 ±0.027 | 0.892 | 342.6 |  |
| eu_close_selloff_continuation_f@v6 | anytime_short | NAS100 | M15 | 10Y | 10857 | -1398.9 | -0.129 ±0.019 | 0.787 | 1416.9 |  |
| eu_close_selloff_continuation_f@v6 | anytime_short | US500 | M15 | 5Y | 5239 | -696.6 | -0.133 ±0.027 | 0.78 | 708.5 |  |
| eu_close_selloff_continuation_f@v6 | anytime_short | US500 | M15 | 10Y | 10664 | -2305.4 | -0.216 ±0.019 | 0.667 | 2317.3 |  |
