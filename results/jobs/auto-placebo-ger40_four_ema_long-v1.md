# JOB auto-placebo-ger40_four_ema_long-v1 | placebo | ger40_four_ema_long@v1 | 2026-10-12 11:37 UTC | 12 runs in 353s
Q: Does ger40_four_ema_long@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_four_ema_long@v1 | base | 5Y | 1734 | +0.6 | +0.000 ±0.000 | screen ✓ |
| ger40_four_ema_long@v1 | base | 10Y | 2910 | +0.4 | +0.000 ±0.000 | screen ✓ |
| ger40_four_ema_long@v1 | flip | 5Y | 1734 | -0.9 | -0.001 ±0.000 |  |
| ger40_four_ema_long@v1 | flip | 10Y | 2910 | -1.4 | -0.000 ±0.000 |  |
| ger40_four_ema_long@v1 | anytime | 5Y | 2211 | +0.4 | +0.000 ±0.000 | screen ✓ |
| ger40_four_ema_long@v1 | anytime | 10Y | 3938 | +0.2 | +0.000 ±0.000 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v1 | 5Y | 1734 | +0.000 | -0.001 | -0.000 | +0.000 | 0.001 | beats the placebo |
| ger40_four_ema_long@v1 | 10Y | 2910 | +0.000 | -0.001 | -0.000 | -0.000 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v1 (timing) | 5Y | 1734 | 2211 | +0.000 | +0.000 | +0.000 | +0.000 | 0.025 | beats any moment |
| ger40_four_ema_long@v1 (timing) | 10Y | 2910 | 3938 | +0.000 | +0.000 | +0.000 | +0.000 | 0.064 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v1 | base | GER40 | M1 | 5Y | 722 | +0.2 | +0.000 ±0.000 | 1.159 | 0.1 |  |
| ger40_four_ema_long@v1 | base | GER40 | M1 | 10Y | 1046 | +0.2 | +0.000 ±0.000 | 1.08 | 0.2 |  |
| ger40_four_ema_long@v1 | base | GER40 | M5 | 5Y | 1012 | +0.3 | +0.000 ±0.000 | 1.204 | 0.1 |  |
| ger40_four_ema_long@v1 | base | GER40 | M5 | 10Y | 1864 | +0.2 | +0.000 ±0.000 | 1.054 | 0.3 |  |
| ger40_four_ema_long@v1 | flip | GER40 | M1 | 5Y | 722 | -0.3 | -0.000 ±0.000 | 0.835 | 0.3 |  |
| ger40_four_ema_long@v1 | flip | GER40 | M1 | 10Y | 1046 | -0.5 | -0.000 ±0.000 | 0.825 | 0.5 |  |
| ger40_four_ema_long@v1 | flip | GER40 | M5 | 5Y | 1012 | -0.6 | -0.001 ±0.000 | 0.73 | 0.7 |  |
| ger40_four_ema_long@v1 | flip | GER40 | M5 | 10Y | 1864 | -0.9 | -0.001 ±0.000 | 0.772 | 1.0 |  |
| ger40_four_ema_long@v1 | anytime | GER40 | M1 | 5Y | 943 | +0.2 | +0.000 ±0.000 | 1.095 | 0.1 |  |
| ger40_four_ema_long@v1 | anytime | GER40 | M1 | 10Y | 1486 | +0.2 | +0.000 ±0.000 | 1.054 | 0.2 |  |
| ger40_four_ema_long@v1 | anytime | GER40 | M5 | 5Y | 1268 | +0.3 | +0.000 ±0.000 | 1.098 | 0.2 |  |
| ger40_four_ema_long@v1 | anytime | GER40 | M5 | 10Y | 2452 | -0.0 | -0.000 ±0.000 | 0.996 | 0.4 |  |
