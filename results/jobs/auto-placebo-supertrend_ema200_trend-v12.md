# JOB auto-placebo-supertrend_ema200_trend-v12 | placebo | supertrend_ema200_trend@v12 | 2026-10-16 11:55 UTC | 32 runs in 208s
Q: Does supertrend_ema200_trend@v12's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +202.4 | +0.182 ±0.083 | screen ✓ |
| supertrend_ema200_trend@v12 | flip | 5Y | 672 | -73.0 | -0.109 ±0.053 |  |
| supertrend_ema200_trend@v12 | flip | 10Y | 1114 | -152.6 | -0.137 ±0.043 |  |
| supertrend_ema200_trend@v12 | anytime_long | 5Y | 4888 | +47.3 | +0.010 ±0.017 | screen ✓ |
| supertrend_ema200_trend@v12 | anytime_long | 10Y | 8869 | -172.1 | -0.019 ±0.013 |  |
| supertrend_ema200_trend@v12 | anytime_short | 5Y | 5047 | -163.1 | -0.032 ±0.013 |  |
| supertrend_ema200_trend@v12 | anytime_short | 10Y | 9187 | -510.5 | -0.056 ±0.010 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | 5Y | 672 | +0.170 | -0.109 | +0.030 | +0.097 | 0.001 | beats the placebo |
| supertrend_ema200_trend@v12 | 10Y | 1114 | +0.182 | -0.137 | +0.020 | +0.079 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 (timing) | 5Y | 672 | 9935 | +0.170 | -0.012 | +0.001 | +0.042 | 0.001 | beats any moment |
| supertrend_ema200_trend@v12 (timing) | 10Y | 1114 | 18056 | +0.182 | -0.038 | -0.029 | +0.006 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v12 | flip | BTCUSD | H1 | 5Y | 206 | -22.8 | -0.110 ±0.098 | 0.752 | 24.5 |  |
| supertrend_ema200_trend@v12 | flip | BTCUSD | H1 | 10Y | 351 | -56.0 | -0.160 ±0.084 | 0.674 | 64.0 | ! |
| supertrend_ema200_trend@v12 | flip | BTCUSD | H4 | 5Y | 89 | -14.3 | -0.160 ±0.145 | 0.654 | 15.0 | n<100 |
| supertrend_ema200_trend@v12 | flip | BTCUSD | H4 | 10Y | 157 | -36.2 | -0.231 ±0.108 | 0.537 | 39.0 | ! |
| supertrend_ema200_trend@v12 | flip | XAUUSD | H1 | 5Y | 250 | -14.9 | -0.060 ±0.088 | 0.856 | 26.6 |  |
| supertrend_ema200_trend@v12 | flip | XAUUSD | H1 | 10Y | 406 | -28.5 | -0.070 ±0.069 | 0.831 | 33.9 |  |
| supertrend_ema200_trend@v12 | flip | XAUUSD | H4 | 5Y | 127 | -21.1 | -0.166 ±0.117 | 0.642 | 25.1 |  |
| supertrend_ema200_trend@v12 | flip | XAUUSD | H4 | 10Y | 200 | -31.9 | -0.159 ±0.093 | 0.648 | 32.7 |  |
| supertrend_ema200_trend@v12 | anytime_long | BTCUSD | H1 | 5Y | 1534 | -5.4 | -0.004 ±0.034 | 0.982 | 31.4 |  |
| supertrend_ema200_trend@v12 | anytime_long | BTCUSD | H1 | 10Y | 2562 | -112.9 | -0.044 ±0.028 | 0.806 | 145.2 | ! |
| supertrend_ema200_trend@v12 | anytime_long | BTCUSD | H4 | 5Y | 1118 | -1.0 | -0.001 ±0.037 | 0.993 | 24.0 |  |
| supertrend_ema200_trend@v12 | anytime_long | BTCUSD | H4 | 10Y | 1794 | -61.1 | -0.034 ±0.029 | 0.793 | 80.3 | ! |
| supertrend_ema200_trend@v12 | anytime_long | XAUUSD | H1 | 5Y | 1359 | +16.8 | +0.012 ±0.028 | 1.074 | 28.5 |  |
| supertrend_ema200_trend@v12 | anytime_long | XAUUSD | H1 | 10Y | 2691 | -27.8 | -0.010 ±0.021 | 0.942 | 72.3 |  |
| supertrend_ema200_trend@v12 | anytime_long | XAUUSD | H4 | 5Y | 877 | +37.0 | +0.042 ±0.038 | 1.331 | 14.3 |  |
| supertrend_ema200_trend@v12 | anytime_long | XAUUSD | H4 | 10Y | 1822 | +29.6 | +0.016 ±0.024 | 1.132 | 28.6 |  |
| supertrend_ema200_trend@v12 | anytime_short | BTCUSD | H1 | 5Y | 1531 | -19.5 | -0.013 ±0.030 | 0.932 | 47.0 |  |
| supertrend_ema200_trend@v12 | anytime_short | BTCUSD | H1 | 10Y | 2615 | -182.5 | -0.070 ±0.024 | 0.69 | 197.1 | ! |
| supertrend_ema200_trend@v12 | anytime_short | BTCUSD | H4 | 5Y | 1139 | -32.3 | -0.028 ±0.023 | 0.794 | 47.2 |  |
| supertrend_ema200_trend@v12 | anytime_short | BTCUSD | H4 | 10Y | 1960 | -123.6 | -0.063 ±0.021 | 0.609 | 135.9 | ! |
| supertrend_ema200_trend@v12 | anytime_short | XAUUSD | H1 | 5Y | 1389 | -73.2 | -0.053 ±0.025 | 0.71 | 75.9 |  |
| supertrend_ema200_trend@v12 | anytime_short | XAUUSD | H1 | 10Y | 2758 | -142.0 | -0.052 ±0.018 | 0.716 | 144.3 |  |
| supertrend_ema200_trend@v12 | anytime_short | XAUUSD | H4 | 5Y | 988 | -38.2 | -0.039 ±0.021 | 0.709 | 42.0 |  |
| supertrend_ema200_trend@v12 | anytime_short | XAUUSD | H4 | 10Y | 1854 | -62.3 | -0.034 ±0.017 | 0.756 | 69.2 |  |

Data warnings:
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
