# JOB auto-placebo-supertrend_ema200_trend-v15 | placebo | supertrend_ema200_trend@v15 | 2026-10-25 17:28 UTC | 32 runs in 274s
Q: Does supertrend_ema200_trend@v15's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | base | 5Y | 297 | +126.2 | +0.425 ±0.165 | screen ✓ |
| supertrend_ema200_trend@v15 | base | 10Y | 440 | +199.3 | +0.453 ±0.162 | screen ✓ |
| supertrend_ema200_trend@v15 | flip | 5Y | 297 | -79.5 | -0.268 ±0.080 |  |
| supertrend_ema200_trend@v15 | flip | 10Y | 440 | -124.5 | -0.283 ±0.067 |  |
| supertrend_ema200_trend@v15 | anytime_long | 5Y | 4889 | +46.6 | +0.010 ±0.017 | screen ✓ |
| supertrend_ema200_trend@v15 | anytime_long | 10Y | 8869 | -172.1 | -0.019 ±0.013 |  |
| supertrend_ema200_trend@v15 | anytime_short | 5Y | 5050 | -161.9 | -0.032 ±0.013 |  |
| supertrend_ema200_trend@v15 | anytime_short | 10Y | 9187 | -510.5 | -0.056 ±0.010 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | 5Y | 297 | +0.425 | -0.268 | +0.077 | +0.198 | 0.001 | beats the placebo |
| supertrend_ema200_trend@v15 | 10Y | 440 | +0.453 | -0.283 | +0.086 | +0.187 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 (timing) | 5Y | 297 | 8951 | +0.425 | -0.009 | +0.003 | +0.075 | 0.001 | beats any moment |
| supertrend_ema200_trend@v15 (timing) | 10Y | 440 | 16202 | +0.453 | -0.038 | -0.032 | +0.031 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 5Y | 125 | +43.0 | +0.344 ±0.275 | 1.932 | 8.6 |  |
| supertrend_ema200_trend@v15 | base | BTCUSD | H1 | 10Y | 178 | +66.4 | +0.373 ±0.275 | 1.876 | 14.6 | ! |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 5Y | 53 | +28.9 | +0.545 ±0.428 | 2.773 | 4.6 | n<100 |
| supertrend_ema200_trend@v15 | base | BTCUSD | H4 | 10Y | 87 | +56.9 | +0.654 ±0.432 | 2.844 | 4.8 | n<100 ! |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 5Y | 75 | +37.7 | +0.502 ±0.275 | 2.486 | 3.8 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H1 | 10Y | 110 | +46.2 | +0.420 ±0.222 | 2.249 | 5.1 |  |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 5Y | 44 | +16.7 | +0.379 ±0.382 | 2.253 | 3.9 | n<100 |
| supertrend_ema200_trend@v15 | base | XAUUSD | H4 | 10Y | 65 | +29.8 | +0.459 ±0.413 | 2.498 | 6.0 | n<100 |
| supertrend_ema200_trend@v15 | flip | BTCUSD | H1 | 5Y | 125 | -25.4 | -0.204 ±0.124 | 0.59 | 25.5 |  |
| supertrend_ema200_trend@v15 | flip | BTCUSD | H1 | 10Y | 178 | -40.6 | -0.228 ±0.108 | 0.564 | 40.8 | ! |
| supertrend_ema200_trend@v15 | flip | BTCUSD | H4 | 5Y | 53 | -22.6 | -0.426 ±0.181 | 0.33 | 22.6 | n<100 |
| supertrend_ema200_trend@v15 | flip | BTCUSD | H4 | 10Y | 87 | -40.5 | -0.466 ±0.140 | 0.287 | 40.7 | n<100 ! |
| supertrend_ema200_trend@v15 | flip | XAUUSD | H1 | 5Y | 75 | -18.1 | -0.241 ±0.165 | 0.556 | 22.8 | n<100 |
| supertrend_ema200_trend@v15 | flip | XAUUSD | H1 | 10Y | 110 | -24.4 | -0.221 ±0.135 | 0.576 | 25.6 |  |
| supertrend_ema200_trend@v15 | flip | XAUUSD | H4 | 5Y | 44 | -13.4 | -0.305 ±0.206 | 0.467 | 18.4 | n<100 |
| supertrend_ema200_trend@v15 | flip | XAUUSD | H4 | 10Y | 65 | -19.0 | -0.292 ±0.168 | 0.476 | 22.9 | n<100 |
| supertrend_ema200_trend@v15 | anytime_long | BTCUSD | H1 | 5Y | 1534 | -5.9 | -0.004 ±0.034 | 0.98 | 31.4 |  |
| supertrend_ema200_trend@v15 | anytime_long | BTCUSD | H1 | 10Y | 2562 | -112.9 | -0.044 ±0.028 | 0.806 | 145.2 | ! |
| supertrend_ema200_trend@v15 | anytime_long | BTCUSD | H4 | 5Y | 1119 | -1.3 | -0.001 ±0.037 | 0.992 | 24.0 |  |
| supertrend_ema200_trend@v15 | anytime_long | BTCUSD | H4 | 10Y | 1794 | -61.1 | -0.034 ±0.029 | 0.793 | 80.3 | ! |
| supertrend_ema200_trend@v15 | anytime_long | XAUUSD | H1 | 5Y | 1359 | +16.8 | +0.012 ±0.028 | 1.074 | 28.5 |  |
| supertrend_ema200_trend@v15 | anytime_long | XAUUSD | H1 | 10Y | 2691 | -27.8 | -0.010 ±0.021 | 0.942 | 72.3 |  |
| supertrend_ema200_trend@v15 | anytime_long | XAUUSD | H4 | 5Y | 877 | +37.0 | +0.042 ±0.038 | 1.331 | 14.3 |  |
| supertrend_ema200_trend@v15 | anytime_long | XAUUSD | H4 | 10Y | 1822 | +29.6 | +0.016 ±0.024 | 1.132 | 28.6 |  |
| supertrend_ema200_trend@v15 | anytime_short | BTCUSD | H1 | 5Y | 1531 | -18.8 | -0.012 ±0.030 | 0.935 | 47.0 |  |
| supertrend_ema200_trend@v15 | anytime_short | BTCUSD | H1 | 10Y | 2615 | -182.5 | -0.070 ±0.024 | 0.69 | 197.1 | ! |
| supertrend_ema200_trend@v15 | anytime_short | BTCUSD | H4 | 5Y | 1142 | -31.7 | -0.028 ±0.023 | 0.797 | 47.2 |  |
| supertrend_ema200_trend@v15 | anytime_short | BTCUSD | H4 | 10Y | 1960 | -123.6 | -0.063 ±0.021 | 0.609 | 135.9 | ! |
| supertrend_ema200_trend@v15 | anytime_short | XAUUSD | H1 | 5Y | 1389 | -73.2 | -0.053 ±0.025 | 0.71 | 75.9 |  |
| supertrend_ema200_trend@v15 | anytime_short | XAUUSD | H1 | 10Y | 2758 | -142.0 | -0.052 ±0.018 | 0.716 | 144.3 |  |
| supertrend_ema200_trend@v15 | anytime_short | XAUUSD | H4 | 5Y | 988 | -38.2 | -0.039 ±0.021 | 0.709 | 42.0 |  |
| supertrend_ema200_trend@v15 | anytime_short | XAUUSD | H4 | 10Y | 1854 | -62.3 | -0.034 ±0.017 | 0.756 | 69.2 |  |

Data warnings:
- supertrend_ema200_trend@v15|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
