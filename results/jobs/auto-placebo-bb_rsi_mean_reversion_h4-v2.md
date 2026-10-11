# JOB auto-placebo-bb_rsi_mean_reversion_h4-v2 | placebo | bb_rsi_mean_reversion_h4@v2 | 2026-10-11 21:49 UTC | 16 runs in 55s
Q: Does bb_rsi_mean_reversion_h4@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | base | 5Y | 633 | +24.2 | +0.038 ±0.056 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | base | 10Y | 1319 | +16.6 | +0.013 ±0.039 |  |
| bb_rsi_mean_reversion_h4@v2 | flip | 5Y | 599 | -40.0 | -0.067 ±0.055 |  |
| bb_rsi_mean_reversion_h4@v2 | flip | 10Y | 1242 | -81.7 | -0.066 ±0.039 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_long | 5Y | 2490 | -84.1 | -0.034 ±0.025 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_long | 10Y | 5054 | -158.2 | -0.031 ±0.018 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_short | 5Y | 2538 | -24.9 | -0.010 ±0.025 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_short | 10Y | 5122 | -100.8 | -0.020 ±0.018 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | 5Y | 586 (47 + 13 unpaired) | +0.042 | -0.069 | -0.014 | +0.043 | 0.056 | no better than a random direction |
| bb_rsi_mean_reversion_h4@v2 | 10Y | 1217 (102 + 25 unpaired) | +0.003 | -0.066 | -0.030 | +0.007 | 0.067 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 (timing) | 5Y | 633 | 5028 | +0.038 | -0.022 | -0.021 | +0.025 | 0.018 | beats any moment |
| bb_rsi_mean_reversion_h4@v2 (timing) | 10Y | 1319 | 10176 | +0.013 | -0.025 | -0.025 | +0.009 | 0.038 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | base | EURUSD | H4 | 5Y | 311 | +17.4 | +0.056 ±0.073 | 1.206 | 9.7 |  |
| bb_rsi_mean_reversion_h4@v2 | base | EURUSD | H4 | 10Y | 650 | -11.5 | -0.018 ±0.048 | 0.941 | 31.8 |  |
| bb_rsi_mean_reversion_h4@v2 | base | GBPUSD | H4 | 5Y | 322 | +6.8 | +0.021 ±0.085 | 1.057 | 18.5 |  |
| bb_rsi_mean_reversion_h4@v2 | base | GBPUSD | H4 | 10Y | 669 | +28.1 | +0.042 ±0.062 | 1.111 | 18.5 |  |
| bb_rsi_mean_reversion_h4@v2 | flip | EURUSD | H4 | 5Y | 302 | -26.9 | -0.089 ±0.070 | 0.734 | 38.2 |  |
| bb_rsi_mean_reversion_h4@v2 | flip | EURUSD | H4 | 10Y | 628 | -29.8 | -0.047 ±0.048 | 0.848 | 43.7 |  |
| bb_rsi_mean_reversion_h4@v2 | flip | GBPUSD | H4 | 5Y | 297 | -13.1 | -0.044 ±0.086 | 0.888 | 17.1 |  |
| bb_rsi_mean_reversion_h4@v2 | flip | GBPUSD | H4 | 10Y | 614 | -51.9 | -0.085 ±0.061 | 0.801 | 57.4 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_long | EURUSD | H4 | 5Y | 1198 | -38.4 | -0.032 ±0.033 | 0.883 | 45.4 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_long | EURUSD | H4 | 10Y | 2383 | -71.8 | -0.030 ±0.023 | 0.889 | 77.0 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_long | GBPUSD | H4 | 5Y | 1292 | -45.7 | -0.035 ±0.038 | 0.895 | 50.1 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_long | GBPUSD | H4 | 10Y | 2671 | -86.5 | -0.032 ±0.028 | 0.911 | 100.9 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_short | EURUSD | H4 | 5Y | 1223 | -4.6 | -0.004 ±0.033 | 0.986 | 26.6 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_short | EURUSD | H4 | 10Y | 2418 | -37.3 | -0.015 ±0.023 | 0.942 | 45.4 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_short | GBPUSD | H4 | 5Y | 1315 | -20.3 | -0.015 ±0.038 | 0.953 | 53.8 |  |
| bb_rsi_mean_reversion_h4@v2 | anytime_short | GBPUSD | H4 | 10Y | 2704 | -63.6 | -0.024 ±0.028 | 0.933 | 81.5 |  |
