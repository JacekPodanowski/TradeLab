# JOB auto-placebo-ger40_four_ema_long-v2 | placebo | ger40_four_ema_long@v2 | 2026-10-12 12:56 UTC | 12 runs in 282s
Q: Does ger40_four_ema_long@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base | 5Y | 1734 | +28.4 | +0.016 ±0.010 | screen ✓ |
| ger40_four_ema_long@v2 | base | 10Y | 2910 | +24.3 | +0.008 ±0.007 | screen ✓ |
| ger40_four_ema_long@v2 | flip | 5Y | 1734 | -40.1 | -0.023 ±0.010 |  |
| ger40_four_ema_long@v2 | flip | 10Y | 2910 | -57.6 | -0.020 ±0.007 |  |
| ger40_four_ema_long@v2 | anytime | 5Y | 2211 | +21.3 | +0.010 ±0.009 | screen ✓ |
| ger40_four_ema_long@v2 | anytime | 10Y | 3938 | +10.8 | +0.003 ±0.006 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | 5Y | 1734 | +0.016 | -0.023 | -0.003 | +0.006 | 0.001 | beats the placebo |
| ger40_four_ema_long@v2 | 10Y | 2910 | +0.008 | -0.020 | -0.005 | +0.001 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 (timing) | 5Y | 1734 | 2211 | +0.016 | +0.010 | +0.009 | +0.014 | 0.017 | beats any moment |
| ger40_four_ema_long@v2 (timing) | 10Y | 2910 | 3938 | +0.008 | +0.003 | +0.003 | +0.007 | 0.007 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base | GER40 | M1 | 5Y | 722 | +10.2 | +0.014 ±0.016 | 1.145 | 4.4 |  |
| ger40_four_ema_long@v2 | base | GER40 | M1 | 10Y | 1046 | +11.1 | +0.011 ±0.013 | 1.114 | 4.4 |  |
| ger40_four_ema_long@v2 | base | GER40 | M5 | 5Y | 1012 | +18.2 | +0.018 ±0.012 | 1.234 | 5.1 |  |
| ger40_four_ema_long@v2 | base | GER40 | M5 | 10Y | 1864 | +13.3 | +0.007 ±0.008 | 1.099 | 9.9 |  |
| ger40_four_ema_long@v2 | flip | GER40 | M1 | 5Y | 722 | -11.8 | -0.016 ±0.017 | 0.864 | 13.9 |  |
| ger40_four_ema_long@v2 | flip | GER40 | M1 | 10Y | 1046 | -17.1 | -0.016 ±0.013 | 0.855 | 19.1 |  |
| ger40_four_ema_long@v2 | flip | GER40 | M5 | 5Y | 1012 | -28.3 | -0.028 ±0.012 | 0.737 | 30.9 |  |
| ger40_four_ema_long@v2 | flip | GER40 | M5 | 10Y | 1864 | -40.5 | -0.022 ±0.008 | 0.763 | 43.5 |  |
| ger40_four_ema_long@v2 | anytime | GER40 | M1 | 5Y | 943 | +8.5 | +0.009 ±0.015 | 1.089 | 5.4 |  |
| ger40_four_ema_long@v2 | anytime | GER40 | M1 | 10Y | 1486 | +8.0 | +0.005 ±0.011 | 1.057 | 6.5 |  |
| ger40_four_ema_long@v2 | anytime | GER40 | M5 | 5Y | 1268 | +12.7 | +0.010 ±0.012 | 1.101 | 6.7 |  |
| ger40_four_ema_long@v2 | anytime | GER40 | M5 | 10Y | 2452 | +2.8 | +0.001 ±0.008 | 1.013 | 14.6 |  |
