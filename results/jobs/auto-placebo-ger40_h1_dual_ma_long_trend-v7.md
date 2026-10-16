# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v7 | placebo | ger40_h1_dual_ma_long_trend@v7 | 2026-10-16 06:47 UTC | 6 runs in 43s
Q: Does ger40_h1_dual_ma_long_trend@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v7 | base | 5Y | 300 | +85.2 | +0.284 ±0.142 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | base | 10Y | 642 | +92.1 | +0.144 ±0.085 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | flip | 5Y | 300 | -86.6 | -0.289 ±0.128 |  |
| ger40_h1_dual_ma_long_trend@v7 | flip | 10Y | 642 | -120.1 | -0.187 ±0.081 |  |
| ger40_h1_dual_ma_long_trend@v7 | anytime | 5Y | 795 | +64.0 | +0.081 ±0.088 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | anytime | 10Y | 1665 | +38.6 | +0.023 ±0.055 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v7 | 5Y | 300 | +0.284 | -0.289 | -0.003 | +0.115 | 0.001 | beats the placebo |
| ger40_h1_dual_ma_long_trend@v7 | 10Y | 642 | +0.143 | -0.187 | -0.021 | +0.051 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v7 (timing) | 5Y | 300 | 795 | +0.284 | +0.081 | +0.082 | +0.198 | 0.001 | beats any moment |
| ger40_h1_dual_ma_long_trend@v7 (timing) | 10Y | 642 | 1665 | +0.143 | +0.023 | +0.022 | +0.093 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 5Y | 300 | +85.2 | +0.284 ±0.142 | 1.622 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 10Y | 642 | +92.1 | +0.144 ±0.085 | 1.325 | 14.6 |  |
| ger40_h1_dual_ma_long_trend@v7 | flip | GER40 | H1 | 5Y | 300 | -86.6 | -0.289 ±0.128 | 0.587 | 104.3 |  |
| ger40_h1_dual_ma_long_trend@v7 | flip | GER40 | H1 | 10Y | 642 | -120.1 | -0.187 ±0.081 | 0.682 | 122.0 |  |
| ger40_h1_dual_ma_long_trend@v7 | anytime | GER40 | H1 | 5Y | 795 | +64.0 | +0.081 ±0.088 | 1.14 | 22.2 |  |
| ger40_h1_dual_ma_long_trend@v7 | anytime | GER40 | H1 | 10Y | 1665 | +38.6 | +0.023 ±0.055 | 1.043 | 48.2 |  |
