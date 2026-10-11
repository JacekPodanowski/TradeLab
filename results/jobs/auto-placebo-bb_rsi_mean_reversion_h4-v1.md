# JOB auto-placebo-bb_rsi_mean_reversion_h4-v1 | placebo | bb_rsi_mean_reversion_h4@v1 | 2026-10-11 20:16 UTC | 16 runs in 73s
Q: Does bb_rsi_mean_reversion_h4@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v1 | base | 5Y | 630 | +20.3 | +0.032 ±0.056 | screen ✓ |
| bb_rsi_mean_reversion_h4@v1 | base | 10Y | 1302 | +3.2 | +0.002 ±0.040 |  |
| bb_rsi_mean_reversion_h4@v1 | flip | 5Y | 587 | -37.3 | -0.064 ±0.057 |  |
| bb_rsi_mean_reversion_h4@v1 | flip | 10Y | 1216 | -76.8 | -0.063 ±0.041 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_long | 5Y | 2419 | -80.5 | -0.033 ±0.026 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_long | 10Y | 4886 | -164.5 | -0.034 ±0.019 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_short | 5Y | 2461 | -25.0 | -0.010 ±0.026 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_short | 10Y | 4953 | -89.5 | -0.018 ±0.019 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v1 | 5Y | 571 (59 + 16 unpaired) | +0.036 | -0.065 | -0.015 | +0.040 | 0.064 | no better than a random direction |
| bb_rsi_mean_reversion_h4@v1 | 10Y | 1175 (127 + 41 unpaired) | +0.003 | -0.062 | -0.029 | +0.009 | 0.089 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v1 (timing) | 5Y | 630 | 4880 | +0.032 | -0.022 | -0.023 | +0.028 | 0.033 | beats any moment |
| bb_rsi_mean_reversion_h4@v1 (timing) | 10Y | 1302 | 9839 | +0.003 | -0.026 | -0.025 | +0.009 | 0.102 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v1 | base | EURUSD | H4 | 5Y | 310 | +17.2 | +0.055 ±0.073 | 1.203 | 9.7 |  |
| bb_rsi_mean_reversion_h4@v1 | base | EURUSD | H4 | 10Y | 647 | -10.6 | -0.016 ±0.049 | 0.946 | 30.6 |  |
| bb_rsi_mean_reversion_h4@v1 | base | GBPUSD | H4 | 5Y | 320 | +3.1 | +0.010 ±0.084 | 1.026 | 21.7 |  |
| bb_rsi_mean_reversion_h4@v1 | base | GBPUSD | H4 | 10Y | 655 | +13.9 | +0.021 ±0.064 | 1.055 | 21.7 |  |
| bb_rsi_mean_reversion_h4@v1 | flip | EURUSD | H4 | 5Y | 298 | -26.9 | -0.090 ±0.071 | 0.732 | 37.6 |  |
| bb_rsi_mean_reversion_h4@v1 | flip | EURUSD | H4 | 10Y | 619 | -29.1 | -0.047 ±0.050 | 0.849 | 42.2 |  |
| bb_rsi_mean_reversion_h4@v1 | flip | GBPUSD | H4 | 5Y | 289 | -10.3 | -0.036 ±0.090 | 0.908 | 18.3 |  |
| bb_rsi_mean_reversion_h4@v1 | flip | GBPUSD | H4 | 10Y | 597 | -47.7 | -0.080 ±0.065 | 0.813 | 52.5 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_long | EURUSD | H4 | 5Y | 1170 | -34.3 | -0.029 ±0.034 | 0.891 | 45.1 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_long | EURUSD | H4 | 10Y | 2338 | -73.2 | -0.031 ±0.024 | 0.884 | 82.2 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_long | GBPUSD | H4 | 5Y | 1249 | -46.2 | -0.037 ±0.040 | 0.89 | 50.3 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_long | GBPUSD | H4 | 10Y | 2548 | -91.3 | -0.036 ±0.030 | 0.902 | 97.3 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_short | EURUSD | H4 | 5Y | 1198 | -4.5 | -0.004 ±0.033 | 0.986 | 30.3 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_short | EURUSD | H4 | 10Y | 2377 | -33.0 | -0.014 ±0.024 | 0.948 | 47.3 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_short | GBPUSD | H4 | 5Y | 1263 | -20.5 | -0.016 ±0.040 | 0.95 | 54.0 |  |
| bb_rsi_mean_reversion_h4@v1 | anytime_short | GBPUSD | H4 | 10Y | 2576 | -56.5 | -0.022 ±0.030 | 0.937 | 80.3 |  |
