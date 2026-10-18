# JOB auto-placebo-nas100_macd_session-v3 | placebo | nas100_macd_session@v3 | 2026-10-18 00:33 UTC | 8 runs in 58s
Q: Does nas100_macd_session@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | base | 5Y | 187 | +26.1 | +0.140 ±0.120 | screen ✓ |
| nas100_macd_session@v3 | base | 10Y | 337 | +31.3 | +0.093 ±0.088 | screen ✓ |
| nas100_macd_session@v3 | flip | 5Y | 185 | -38.8 | -0.210 ±0.117 |  |
| nas100_macd_session@v3 | flip | 10Y | 335 | -65.1 | -0.194 ±0.088 |  |
| nas100_macd_session@v3 | anytime_long | 5Y | 784 | +4.5 | +0.006 ±0.059 |  |
| nas100_macd_session@v3 | anytime_long | 10Y | 1496 | -35.4 | -0.024 ±0.043 |  |
| nas100_macd_session@v3 | anytime_short | 5Y | 89 | -1.2 | -0.013 ±0.183 | n<100 |
| nas100_macd_session@v3 | anytime_short | 10Y | 89 | -1.2 | -0.013 ±0.183 | n<100 |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | 5Y | 184 (3 + 1 unpaired) | +0.142 | -0.205 | -0.030 | +0.085 | 0.009 | beats the placebo |
| nas100_macd_session@v3 | 10Y | 331 (6 + 4 unpaired) | +0.092 | -0.187 | -0.045 | +0.041 | 0.007 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| nas100_macd_session@v3 (timing) | 5Y | 187 | 873 | +0.140 | +0.004 | +0.008 | +0.113 | 0.017 | beats any moment |
| nas100_macd_session@v3 (timing) | 10Y | 337 | 1585 | +0.093 | -0.023 | -0.024 | +0.055 | 0.009 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | base | NAS100 | H1 | 5Y | 187 | +26.1 | +0.140 ±0.120 | 1.344 | 7.1 |  |
| nas100_macd_session@v3 | base | NAS100 | H1 | 10Y | 337 | +31.3 | +0.093 ±0.088 | 1.222 | 13.6 |  |
| nas100_macd_session@v3 | flip | NAS100 | H1 | 5Y | 185 | -38.8 | -0.210 ±0.117 | 0.635 | 40.1 |  |
| nas100_macd_session@v3 | flip | NAS100 | H1 | 10Y | 335 | -65.1 | -0.194 ±0.088 | 0.661 | 66.3 |  |
| nas100_macd_session@v3 | anytime_long | NAS100 | H1 | 5Y | 784 | +4.5 | +0.006 ±0.059 | 1.012 | 20.3 |  |
| nas100_macd_session@v3 | anytime_long | NAS100 | H1 | 10Y | 1496 | -35.4 | -0.024 ±0.043 | 0.952 | 54.6 |  |
| nas100_macd_session@v3 | anytime_short | NAS100 | H1 | 5Y | 89 | -1.2 | -0.013 ±0.183 | 0.974 | 7.5 | n<100 |
| nas100_macd_session@v3 | anytime_short | NAS100 | H1 | 10Y | 89 | -1.2 | -0.013 ±0.183 | 0.974 | 7.5 | n<100 |
