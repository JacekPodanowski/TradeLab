# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v3 | placebo | ger40_h1_dual_ma_long_trend@v3 | 2026-10-12 12:56 UTC | 6 runs in 23s
Q: Does ger40_h1_dual_ma_long_trend@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v3 | base | 5Y | 477 | +47.7 | +0.100 ±0.081 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v3 | base | 10Y | 950 | +80.6 | +0.085 ±0.055 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v3 | flip | 5Y | 477 | -112.6 | -0.236 ±0.081 |  |
| ger40_h1_dual_ma_long_trend@v3 | flip | 10Y | 950 | -174.9 | -0.184 ±0.053 |  |
| ger40_h1_dual_ma_long_trend@v3 | anytime | 5Y | 1274 | +5.6 | +0.004 ±0.055 |  |
| ger40_h1_dual_ma_long_trend@v3 | anytime | 10Y | 2545 | -7.8 | -0.003 ±0.036 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v3 | 5Y | 477 | +0.100 | -0.236 | -0.068 | +0.004 | 0.001 | beats the placebo |
| ger40_h1_dual_ma_long_trend@v3 | 10Y | 950 | +0.085 | -0.184 | -0.050 | -0.000 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v3 (timing) | 5Y | 477 | 1274 | +0.100 | +0.004 | +0.005 | +0.073 | 0.014 | beats any moment |
| ger40_h1_dual_ma_long_trend@v3 (timing) | 10Y | 950 | 2545 | +0.085 | -0.003 | -0.004 | +0.043 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v3 | base | GER40 | H1 | 5Y | 477 | +47.7 | +0.100 ±0.081 | 1.264 | 11.0 |  |
| ger40_h1_dual_ma_long_trend@v3 | base | GER40 | H1 | 10Y | 950 | +80.6 | +0.085 ±0.055 | 1.233 | 11.9 |  |
| ger40_h1_dual_ma_long_trend@v3 | flip | GER40 | H1 | 5Y | 477 | -112.6 | -0.236 ±0.081 | 0.585 | 112.8 |  |
| ger40_h1_dual_ma_long_trend@v3 | flip | GER40 | H1 | 10Y | 950 | -174.9 | -0.184 ±0.053 | 0.635 | 174.9 |  |
| ger40_h1_dual_ma_long_trend@v3 | anytime | GER40 | H1 | 5Y | 1274 | +5.6 | +0.004 ±0.055 | 1.009 | 44.7 |  |
| ger40_h1_dual_ma_long_trend@v3 | anytime | GER40 | H1 | 10Y | 2545 | -7.8 | -0.003 ±0.036 | 0.993 | 44.7 |  |
