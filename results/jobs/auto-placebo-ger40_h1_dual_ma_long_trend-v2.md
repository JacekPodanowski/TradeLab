# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v2 | placebo | ger40_h1_dual_ma_long_trend@v2 | 2026-10-12 12:56 UTC | 6 runs in 26s
Q: Does ger40_h1_dual_ma_long_trend@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v2 | base | 5Y | 477 | +72.1 | +0.151 ±0.098 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v2 | base | 10Y | 950 | +76.6 | +0.081 ±0.068 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v2 | flip | 5Y | 477 | -115.1 | -0.241 ±0.090 |  |
| ger40_h1_dual_ma_long_trend@v2 | flip | 10Y | 950 | -210.4 | -0.222 ±0.063 |  |
| ger40_h1_dual_ma_long_trend@v2 | anytime | 5Y | 1274 | +25.0 | +0.020 ±0.062 |  |
| ger40_h1_dual_ma_long_trend@v2 | anytime | 10Y | 2545 | -14.5 | -0.006 ±0.043 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v2 | 5Y | 477 | +0.151 | -0.241 | -0.044 | +0.034 | 0.001 | beats the placebo |
| ger40_h1_dual_ma_long_trend@v2 | 10Y | 950 | +0.081 | -0.222 | -0.071 | -0.015 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v2 (timing) | 5Y | 477 | 1274 | +0.151 | +0.020 | +0.020 | +0.096 | 0.005 | beats any moment |
| ger40_h1_dual_ma_long_trend@v2 (timing) | 10Y | 950 | 2545 | +0.081 | -0.006 | -0.004 | +0.049 | 0.004 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v2 | base | GER40 | H1 | 5Y | 477 | +72.1 | +0.151 ±0.098 | 1.319 | 15.3 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | GER40 | H1 | 10Y | 950 | +76.6 | +0.081 ±0.068 | 1.162 | 32.2 |  |
| ger40_h1_dual_ma_long_trend@v2 | flip | GER40 | H1 | 5Y | 477 | -115.1 | -0.241 ±0.090 | 0.623 | 118.7 |  |
| ger40_h1_dual_ma_long_trend@v2 | flip | GER40 | H1 | 10Y | 950 | -210.4 | -0.222 ±0.063 | 0.646 | 210.4 |  |
| ger40_h1_dual_ma_long_trend@v2 | anytime | GER40 | H1 | 5Y | 1274 | +25.0 | +0.020 ±0.062 | 1.035 | 48.5 |  |
| ger40_h1_dual_ma_long_trend@v2 | anytime | GER40 | H1 | 10Y | 2545 | -14.5 | -0.006 ±0.043 | 0.99 | 111.8 |  |
