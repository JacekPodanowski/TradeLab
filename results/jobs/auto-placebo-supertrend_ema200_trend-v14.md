# JOB auto-placebo-supertrend_ema200_trend-v14 | placebo | supertrend_ema200_trend@v14 | 2026-10-18 00:46 UTC | 32 runs in 284s
Q: Does supertrend_ema200_trend@v14's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v14 | base | 5Y | 438 | +120.3 | +0.275 ±0.125 | screen ✓ |
| supertrend_ema200_trend@v14 | base | 10Y | 717 | +191.2 | +0.267 ±0.112 | screen ✓ |
| supertrend_ema200_trend@v14 | flip | 5Y | 438 | -66.8 | -0.152 ±0.067 |  |
| supertrend_ema200_trend@v14 | flip | 10Y | 717 | -109.2 | -0.152 ±0.055 |  |
| supertrend_ema200_trend@v14 | anytime_long | 5Y | 4888 | +47.3 | +0.010 ±0.017 | screen ✓ |
| supertrend_ema200_trend@v14 | anytime_long | 10Y | 8869 | -172.1 | -0.019 ±0.013 |  |
| supertrend_ema200_trend@v14 | anytime_short | 5Y | 5047 | -163.1 | -0.032 ±0.013 |  |
| supertrend_ema200_trend@v14 | anytime_short | 10Y | 9187 | -510.5 | -0.056 ±0.010 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v14 | 5Y | 438 | +0.275 | -0.152 | +0.061 | +0.152 | 0.001 | beats the placebo |
| supertrend_ema200_trend@v14 | 10Y | 717 | +0.267 | -0.152 | +0.058 | +0.133 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v14 (timing) | 5Y | 438 | 9935 | +0.275 | -0.012 | +0.008 | +0.063 | 0.001 | beats any moment |
| supertrend_ema200_trend@v14 (timing) | 10Y | 717 | 18056 | +0.267 | -0.038 | -0.024 | +0.023 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v14 | base | BTCUSD | H1 | 5Y | 143 | +34.0 | +0.238 ±0.238 | 1.603 | 5.9 |  |
| supertrend_ema200_trend@v14 | base | BTCUSD | H1 | 10Y | 249 | +47.3 | +0.190 ±0.207 | 1.406 | 20.4 | ! |
| supertrend_ema200_trend@v14 | base | BTCUSD | H4 | 5Y | 67 | +15.8 | +0.236 ±0.386 | 1.593 | 8.5 | n<100 |
| supertrend_ema200_trend@v14 | base | BTCUSD | H4 | 10Y | 117 | +33.9 | +0.290 ±0.331 | 1.699 | 8.5 | ! |
| supertrend_ema200_trend@v14 | base | XAUUSD | H1 | 5Y | 150 | +38.7 | +0.258 ±0.174 | 1.693 | 6.8 |  |
| supertrend_ema200_trend@v14 | base | XAUUSD | H1 | 10Y | 230 | +63.9 | +0.278 ±0.152 | 1.762 | 6.8 |  |
| supertrend_ema200_trend@v14 | base | XAUUSD | H4 | 5Y | 78 | +31.8 | +0.408 ±0.290 | 2.321 | 5.3 | n<100 |
| supertrend_ema200_trend@v14 | base | XAUUSD | H4 | 10Y | 121 | +46.1 | +0.381 ±0.273 | 2.144 | 6.9 |  |
| supertrend_ema200_trend@v14 | flip | BTCUSD | H1 | 5Y | 143 | -18.0 | -0.126 ±0.119 | 0.726 | 20.5 |  |
| supertrend_ema200_trend@v14 | flip | BTCUSD | H1 | 10Y | 249 | -32.5 | -0.130 ±0.103 | 0.726 | 40.9 | ! |
| supertrend_ema200_trend@v14 | flip | BTCUSD | H4 | 5Y | 67 | -10.8 | -0.161 ±0.169 | 0.658 | 12.8 | n<100 |
| supertrend_ema200_trend@v14 | flip | BTCUSD | H4 | 10Y | 117 | -24.7 | -0.211 ±0.126 | 0.569 | 27.4 | ! |
| supertrend_ema200_trend@v14 | flip | XAUUSD | H1 | 5Y | 150 | -18.5 | -0.123 ±0.117 | 0.733 | 25.6 |  |
| supertrend_ema200_trend@v14 | flip | XAUUSD | H1 | 10Y | 230 | -28.9 | -0.125 ±0.092 | 0.722 | 31.3 |  |
| supertrend_ema200_trend@v14 | flip | XAUUSD | H4 | 5Y | 78 | -19.5 | -0.250 ±0.154 | 0.527 | 24.2 | n<100 |
| supertrend_ema200_trend@v14 | flip | XAUUSD | H4 | 10Y | 121 | -23.2 | -0.191 ±0.123 | 0.607 | 26.0 |  |
| supertrend_ema200_trend@v14 | anytime_long | BTCUSD | H1 | 5Y | 1534 | -5.4 | -0.004 ±0.034 | 0.982 | 31.4 |  |
| supertrend_ema200_trend@v14 | anytime_long | BTCUSD | H1 | 10Y | 2562 | -112.9 | -0.044 ±0.028 | 0.806 | 145.2 | ! |
| supertrend_ema200_trend@v14 | anytime_long | BTCUSD | H4 | 5Y | 1118 | -1.0 | -0.001 ±0.037 | 0.993 | 24.0 |  |
| supertrend_ema200_trend@v14 | anytime_long | BTCUSD | H4 | 10Y | 1794 | -61.1 | -0.034 ±0.029 | 0.793 | 80.3 | ! |
| supertrend_ema200_trend@v14 | anytime_long | XAUUSD | H1 | 5Y | 1359 | +16.8 | +0.012 ±0.028 | 1.074 | 28.5 |  |
| supertrend_ema200_trend@v14 | anytime_long | XAUUSD | H1 | 10Y | 2691 | -27.8 | -0.010 ±0.021 | 0.942 | 72.3 |  |
| supertrend_ema200_trend@v14 | anytime_long | XAUUSD | H4 | 5Y | 877 | +37.0 | +0.042 ±0.038 | 1.331 | 14.3 |  |
| supertrend_ema200_trend@v14 | anytime_long | XAUUSD | H4 | 10Y | 1822 | +29.6 | +0.016 ±0.024 | 1.132 | 28.6 |  |
| supertrend_ema200_trend@v14 | anytime_short | BTCUSD | H1 | 5Y | 1531 | -19.5 | -0.013 ±0.030 | 0.932 | 47.0 |  |
| supertrend_ema200_trend@v14 | anytime_short | BTCUSD | H1 | 10Y | 2615 | -182.5 | -0.070 ±0.024 | 0.69 | 197.1 | ! |
| supertrend_ema200_trend@v14 | anytime_short | BTCUSD | H4 | 5Y | 1139 | -32.3 | -0.028 ±0.023 | 0.794 | 47.2 |  |
| supertrend_ema200_trend@v14 | anytime_short | BTCUSD | H4 | 10Y | 1960 | -123.6 | -0.063 ±0.021 | 0.609 | 135.9 | ! |
| supertrend_ema200_trend@v14 | anytime_short | XAUUSD | H1 | 5Y | 1389 | -73.2 | -0.053 ±0.025 | 0.71 | 75.9 |  |
| supertrend_ema200_trend@v14 | anytime_short | XAUUSD | H1 | 10Y | 2758 | -142.0 | -0.052 ±0.018 | 0.716 | 144.3 |  |
| supertrend_ema200_trend@v14 | anytime_short | XAUUSD | H4 | 5Y | 988 | -38.2 | -0.039 ±0.021 | 0.709 | 42.0 |  |
| supertrend_ema200_trend@v14 | anytime_short | XAUUSD | H4 | 10Y | 1854 | -62.3 | -0.034 ±0.017 | 0.756 | 69.2 |  |

Data warnings:
- supertrend_ema200_trend@v14|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
