# JOB auto-placebo-usdjpy_h1_donchian_engine-v1 | placebo | usdjpy_h1_donchian_engine@v1 | 2026-11-04 00:26 UTC | 6 runs in 23s
Q: Does usdjpy_h1_donchian_engine@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | 5Y | 332 | +143.7 | +0.433 ±0.195 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | base | 10Y | 638 | +187.9 | +0.294 ±0.139 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | flip | 5Y | 697 | -176.6 | -0.253 ±0.114 |  |
| usdjpy_h1_donchian_engine@v1 | flip | 10Y | 1279 | -280.0 | -0.219 ±0.085 |  |
| usdjpy_h1_donchian_engine@v1 | anytime | 5Y | 1094 | +102.0 | +0.093 ±0.098 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | anytime | 10Y | 2153 | +48.5 | +0.023 ±0.068 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | 5Y | 255 (77 + 442 unpaired) | +0.412 | -0.342 | +0.036 | +0.202 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| usdjpy_h1_donchian_engine@v1 | 10Y | 481 (157 + 798 unpaired) | +0.300 | -0.296 | +0.003 | +0.125 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 (timing) | 5Y | 332 | 1094 | +0.433 | +0.093 | +0.095 | +0.244 | 0.001 | beats any moment |
| usdjpy_h1_donchian_engine@v1 (timing) | 10Y | 638 | 2153 | +0.294 | +0.022 | +0.021 | +0.127 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 5Y | 332 | +143.7 | +0.433 ±0.195 | 1.713 | 14.6 |  |
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 10Y | 638 | +187.9 | +0.294 ±0.139 | 1.454 | 23.2 |  |
| usdjpy_h1_donchian_engine@v1 | flip | USDJPY | H1 | 5Y | 697 | -176.6 | -0.253 ±0.114 | 0.688 | 193.2 |  |
| usdjpy_h1_donchian_engine@v1 | flip | USDJPY | H1 | 10Y | 1279 | -280.0 | -0.219 ±0.085 | 0.73 | 296.0 |  |
| usdjpy_h1_donchian_engine@v1 | anytime | USDJPY | H1 | 5Y | 1094 | +102.0 | +0.093 ±0.098 | 1.131 | 46.0 |  |
| usdjpy_h1_donchian_engine@v1 | anytime | USDJPY | H1 | 10Y | 2153 | +48.5 | +0.023 ±0.068 | 1.031 | 96.1 |  |
