# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v1 | placebo | ger40_h1_dual_ma_long_trend@v1 | 2026-10-11 23:57 UTC | 6 runs in 27s
Q: Does ger40_h1_dual_ma_long_trend@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base | 5Y | 477 | +71.7 | +0.150 ±0.098 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | base | 10Y | 950 | +102.2 | +0.108 ±0.066 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | flip | 5Y | 477 | -110.8 | -0.232 ±0.094 |  |
| ger40_h1_dual_ma_long_trend@v1 | flip | 10Y | 950 | -177.4 | -0.187 ±0.063 |  |
| ger40_h1_dual_ma_long_trend@v1 | anytime | 5Y | 1274 | +37.8 | +0.030 ±0.063 |  |
| ger40_h1_dual_ma_long_trend@v1 | anytime | 10Y | 2545 | +24.8 | +0.010 ±0.042 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | 5Y | 477 | +0.150 | -0.232 | -0.041 | +0.042 | 0.001 | beats the placebo |
| ger40_h1_dual_ma_long_trend@v1 | 10Y | 950 | +0.108 | -0.187 | -0.040 | +0.016 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 (timing) | 5Y | 477 | 1274 | +0.150 | +0.030 | +0.030 | +0.108 | 0.012 | beats any moment |
| ger40_h1_dual_ma_long_trend@v1 (timing) | 10Y | 950 | 2545 | +0.108 | +0.010 | +0.011 | +0.063 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | H1 | 5Y | 477 | +71.7 | +0.150 ±0.098 | 1.316 | 17.7 |  |
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | H1 | 10Y | 950 | +102.2 | +0.108 ±0.066 | 1.237 | 20.0 |  |
| ger40_h1_dual_ma_long_trend@v1 | flip | GER40 | H1 | 5Y | 477 | -110.8 | -0.232 ±0.094 | 0.644 | 114.2 |  |
| ger40_h1_dual_ma_long_trend@v1 | flip | GER40 | H1 | 10Y | 950 | -177.4 | -0.187 ±0.063 | 0.681 | 177.8 |  |
| ger40_h1_dual_ma_long_trend@v1 | anytime | GER40 | H1 | 5Y | 1274 | +37.8 | +0.030 ±0.063 | 1.052 | 54.9 |  |
| ger40_h1_dual_ma_long_trend@v1 | anytime | GER40 | H1 | 10Y | 2545 | +24.8 | +0.010 ±0.042 | 1.018 | 60.3 |  |
