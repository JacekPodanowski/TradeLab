# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v6 | placebo | ger40_h1_dual_ma_long_trend@v6 | 2026-10-13 12:41 UTC | 6 runs in 20s
Q: Does ger40_h1_dual_ma_long_trend@v6's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | flip | 5Y | 477 | -105.2 | -0.220 ±0.102 |  |
| ger40_h1_dual_ma_long_trend@v6 | flip | 10Y | 950 | -174.3 | -0.183 ±0.066 |  |
| ger40_h1_dual_ma_long_trend@v6 | anytime | 5Y | 1274 | +46.8 | +0.037 ±0.068 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | anytime | 10Y | 2545 | +31.3 | +0.012 ±0.044 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 5Y | 477 | +0.192 | -0.221 | -0.014 | +0.075 | 0.001 | beats the placebo |
| ger40_h1_dual_ma_long_trend@v6 | 10Y | 950 | +0.126 | -0.183 | -0.029 | +0.029 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 (timing) | 5Y | 477 | 1274 | +0.192 | +0.037 | +0.036 | +0.120 | 0.003 | beats any moment |
| ger40_h1_dual_ma_long_trend@v6 (timing) | 10Y | 950 | 2545 | +0.126 | +0.012 | +0.013 | +0.070 | 0.002 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | flip | GER40 | H1 | 5Y | 477 | -105.2 | -0.220 ±0.102 | 0.665 | 109.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | flip | GER40 | H1 | 10Y | 950 | -174.3 | -0.183 ±0.066 | 0.689 | 176.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | anytime | GER40 | H1 | 5Y | 1274 | +46.8 | +0.037 ±0.068 | 1.063 | 57.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | anytime | GER40 | H1 | 10Y | 2545 | +31.3 | +0.012 ±0.044 | 1.023 | 65.7 |  |
