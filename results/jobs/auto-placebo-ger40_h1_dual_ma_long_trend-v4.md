# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v4 | placebo | ger40_h1_dual_ma_long_trend@v4 | 2026-10-13 00:31 UTC | 6 runs in 25s
Q: Does ger40_h1_dual_ma_long_trend@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v4 | base | 5Y | 271 | +14.8 | +0.054 ±0.123 |  |
| ger40_h1_dual_ma_long_trend@v4 | base | 10Y | 577 | +44.4 | +0.077 ±0.080 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v4 | flip | 5Y | 271 | -43.8 | -0.162 ±0.129 |  |
| ger40_h1_dual_ma_long_trend@v4 | flip | 10Y | 577 | -93.1 | -0.161 ±0.081 |  |
| ger40_h1_dual_ma_long_trend@v4 | anytime | 5Y | 1274 | +37.8 | +0.030 ±0.063 |  |
| ger40_h1_dual_ma_long_trend@v4 | anytime | 10Y | 2545 | +24.8 | +0.010 ±0.042 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v4 | 5Y | 271 | +0.054 | -0.162 | -0.054 | +0.056 | 0.052 | no better than a random direction |
| ger40_h1_dual_ma_long_trend@v4 | 10Y | 577 | +0.077 | -0.161 | -0.042 | +0.031 | 0.006 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v4 (timing) | 5Y | 271 | 1274 | +0.054 | +0.030 | +0.029 | +0.152 | 0.363 | no better than any moment its filters allow |
| ger40_h1_dual_ma_long_trend@v4 (timing) | 10Y | 577 | 2545 | +0.077 | +0.010 | +0.011 | +0.090 | 0.086 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v4 | base | GER40 | H1 | 5Y | 271 | +14.8 | +0.054 ±0.123 | 1.114 | 22.9 |  |
| ger40_h1_dual_ma_long_trend@v4 | base | GER40 | H1 | 10Y | 577 | +44.4 | +0.077 ±0.080 | 1.175 | 22.9 |  |
| ger40_h1_dual_ma_long_trend@v4 | flip | GER40 | H1 | 5Y | 271 | -43.8 | -0.162 ±0.129 | 0.736 | 60.3 |  |
| ger40_h1_dual_ma_long_trend@v4 | flip | GER40 | H1 | 10Y | 577 | -93.1 | -0.161 ±0.081 | 0.715 | 96.8 |  |
| ger40_h1_dual_ma_long_trend@v4 | anytime | GER40 | H1 | 5Y | 1274 | +37.8 | +0.030 ±0.063 | 1.052 | 54.9 |  |
| ger40_h1_dual_ma_long_trend@v4 | anytime | GER40 | H1 | 10Y | 2545 | +24.8 | +0.010 ±0.042 | 1.018 | 60.3 |  |
