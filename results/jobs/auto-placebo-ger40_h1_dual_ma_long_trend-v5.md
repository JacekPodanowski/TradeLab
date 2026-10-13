# JOB auto-placebo-ger40_h1_dual_ma_long_trend-v5 | placebo | ger40_h1_dual_ma_long_trend@v5 | 2026-10-13 00:32 UTC | 6 runs in 25s
Q: Does ger40_h1_dual_ma_long_trend@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v5 | base | 5Y | 405 | +74.3 | +0.184 ±0.120 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v5 | base | 10Y | 790 | +92.6 | +0.117 ±0.083 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v5 | flip | 5Y | 440 | -115.7 | -0.263 ±0.104 |  |
| ger40_h1_dual_ma_long_trend@v5 | flip | 10Y | 850 | -168.4 | -0.198 ±0.074 |  |
| ger40_h1_dual_ma_long_trend@v5 | anytime | 5Y | 1071 | +20.4 | +0.019 ±0.074 |  |
| ger40_h1_dual_ma_long_trend@v5 | anytime | 10Y | 2037 | +17.8 | +0.009 ±0.052 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v5 | 5Y | 383 (22 + 57 unpaired) | +0.169 | -0.249 | -0.040 | +0.064 | 0.001 | beats the placebo |
| ger40_h1_dual_ma_long_trend@v5 | 10Y | 732 (58 + 118 unpaired) | +0.116 | -0.184 | -0.033 | +0.037 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v5 (timing) | 5Y | 405 | 1071 | +0.184 | +0.019 | +0.017 | +0.116 | 0.003 | beats any moment |
| ger40_h1_dual_ma_long_trend@v5 (timing) | 10Y | 790 | 2037 | +0.117 | +0.009 | +0.006 | +0.072 | 0.004 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v5 | base | GER40 | H1 | 5Y | 405 | +74.3 | +0.184 ±0.120 | 1.339 | 15.4 |  |
| ger40_h1_dual_ma_long_trend@v5 | base | GER40 | H1 | 10Y | 790 | +92.6 | +0.117 ±0.083 | 1.214 | 15.8 |  |
| ger40_h1_dual_ma_long_trend@v5 | flip | GER40 | H1 | 5Y | 440 | -115.7 | -0.263 ±0.104 | 0.631 | 123.2 |  |
| ger40_h1_dual_ma_long_trend@v5 | flip | GER40 | H1 | 10Y | 850 | -168.4 | -0.198 ±0.074 | 0.701 | 171.1 |  |
| ger40_h1_dual_ma_long_trend@v5 | anytime | GER40 | H1 | 5Y | 1071 | +20.4 | +0.019 ±0.074 | 1.03 | 65.8 |  |
| ger40_h1_dual_ma_long_trend@v5 | anytime | GER40 | H1 | 10Y | 2037 | +17.8 | +0.009 ±0.052 | 1.014 | 75.0 |  |
