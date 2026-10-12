# JOB auto-placebo-ger40_late_lunch_long-v1 | placebo | ger40_late_lunch_long@v1 | 2026-10-12 11:37 UTC | 6 runs in 16s
Q: Does ger40_late_lunch_long@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | base | 5Y | 425 | +25.3 | +0.059 ±0.077 | screen ✓ |
| ger40_late_lunch_long@v1 | base | 10Y | 808 | +29.0 | +0.036 ±0.056 | screen ✓ |
| ger40_late_lunch_long@v1 | flip | 5Y | 425 | -50.4 | -0.119 ±0.081 |  |
| ger40_late_lunch_long@v1 | flip | 10Y | 808 | -114.2 | -0.141 ±0.056 |  |
| ger40_late_lunch_long@v1 | anytime | 5Y | 758 | +8.7 | +0.011 ±0.058 |  |
| ger40_late_lunch_long@v1 | anytime | 10Y | 1512 | -20.8 | -0.014 ±0.041 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | 5Y | 425 | +0.059 | -0.119 | -0.029 | +0.043 | 0.029 | beats the placebo |
| ger40_late_lunch_long@v1 | 10Y | 808 | +0.036 | -0.141 | -0.054 | +0.000 | 0.002 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 (timing) | 5Y | 425 | 758 | +0.059 | +0.011 | +0.011 | +0.062 | 0.062 | no better than any moment its filters allow |
| ger40_late_lunch_long@v1 (timing) | 10Y | 808 | 1512 | +0.036 | -0.014 | -0.014 | +0.025 | 0.018 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | base | GER40 | M30 | 5Y | 425 | +25.3 | +0.059 ±0.077 | 1.156 | 12.7 |  |
| ger40_late_lunch_long@v1 | base | GER40 | M30 | 10Y | 808 | +29.0 | +0.036 ±0.056 | 1.093 | 20.2 |  |
| ger40_late_lunch_long@v1 | flip | GER40 | M30 | 5Y | 425 | -50.4 | -0.119 ±0.081 | 0.753 | 58.8 |  |
| ger40_late_lunch_long@v1 | flip | GER40 | M30 | 10Y | 808 | -114.2 | -0.141 ±0.056 | 0.705 | 118.6 |  |
| ger40_late_lunch_long@v1 | anytime | GER40 | M30 | 5Y | 758 | +8.7 | +0.011 ±0.058 | 1.028 | 25.8 |  |
| ger40_late_lunch_long@v1 | anytime | GER40 | M30 | 10Y | 1512 | -20.8 | -0.014 ±0.041 | 0.967 | 59.1 |  |
