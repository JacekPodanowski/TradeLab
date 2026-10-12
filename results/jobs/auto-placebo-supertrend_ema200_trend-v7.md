# JOB auto-placebo-supertrend_ema200_trend-v7 | placebo | supertrend_ema200_trend@v7 | 2026-10-12 12:59 UTC | 32 runs in 145s
Q: Does supertrend_ema200_trend@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | 5Y | 755 | +105.9 | +0.140 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v7 | base | 10Y | 1312 | +224.7 | +0.171 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v7 | flip | 5Y | 755 | -54.4 | -0.072 ±0.059 |  |
| supertrend_ema200_trend@v7 | flip | 10Y | 1311 | -192.1 | -0.147 ±0.046 |  |
| supertrend_ema200_trend@v7 | anytime_long | 5Y | 4387 | +79.6 | +0.018 ±0.022 | screen ✓ |
| supertrend_ema200_trend@v7 | anytime_long | 10Y | 7985 | -96.6 | -0.012 ±0.016 |  |
| supertrend_ema200_trend@v7 | anytime_short | 5Y | 4513 | -175.7 | -0.039 ±0.015 |  |
| supertrend_ema200_trend@v7 | anytime_short | 10Y | 8262 | -492.4 | -0.060 ±0.012 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | 5Y | 755 | +0.140 | -0.072 | +0.034 | +0.112 | 0.015 | beats the placebo |
| supertrend_ema200_trend@v7 | 10Y | 1311 (1 + 0 unpaired) | +0.172 | -0.146 | +0.012 | +0.075 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 (timing) | 5Y | 755 | 8900 | +0.140 | -0.011 | -0.011 | +0.034 | 0.001 | beats any moment |
| supertrend_ema200_trend@v7 (timing) | 10Y | 1312 | 16247 | +0.171 | -0.036 | -0.036 | -0.001 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | BTCUSD | H1 | 5Y | 282 | +46.4 | +0.165 ±0.217 | 1.304 | 19.2 |  |
| supertrend_ema200_trend@v7 | base | BTCUSD | H1 | 10Y | 429 | +96.9 | +0.226 ±0.198 | 1.392 | 20.8 | ! |
| supertrend_ema200_trend@v7 | base | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v7 | base | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v7 | base | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H1 | 10Y | 485 | +73.9 | +0.152 ±0.132 | 1.308 | 22.2 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.374 | 10.4 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H4 | 10Y | 216 | +19.2 | +0.089 ±0.174 | 1.18 | 16.7 |  |
| supertrend_ema200_trend@v7 | flip | BTCUSD | H1 | 5Y | 282 | +5.0 | +0.018 ±0.096 | 1.039 | 13.4 |  |
| supertrend_ema200_trend@v7 | flip | BTCUSD | H1 | 10Y | 428 | -64.5 | -0.151 ±0.082 | 0.729 | 74.5 | ! |
| supertrend_ema200_trend@v7 | flip | BTCUSD | H4 | 5Y | 118 | -18.3 | -0.155 ±0.147 | 0.718 | 22.8 |  |
| supertrend_ema200_trend@v7 | flip | BTCUSD | H4 | 10Y | 182 | -52.8 | -0.290 ±0.122 | 0.536 | 56.0 | ! |
| supertrend_ema200_trend@v7 | flip | XAUUSD | H1 | 5Y | 251 | -26.6 | -0.106 ±0.105 | 0.8 | 29.3 |  |
| supertrend_ema200_trend@v7 | flip | XAUUSD | H1 | 10Y | 485 | -49.4 | -0.102 ±0.075 | 0.808 | 58.7 |  |
| supertrend_ema200_trend@v7 | flip | XAUUSD | H4 | 5Y | 104 | -14.6 | -0.141 ±0.162 | 0.744 | 21.5 |  |
| supertrend_ema200_trend@v7 | flip | XAUUSD | H4 | 10Y | 216 | -25.5 | -0.118 ±0.111 | 0.778 | 28.5 |  |
| supertrend_ema200_trend@v7 | anytime_long | BTCUSD | H1 | 5Y | 1379 | +1.8 | +0.001 ±0.049 | 1.006 | 45.6 |  |
| supertrend_ema200_trend@v7 | anytime_long | BTCUSD | H1 | 10Y | 2291 | -91.5 | -0.040 ±0.038 | 0.836 | 132.9 | ! |
| supertrend_ema200_trend@v7 | anytime_long | BTCUSD | H4 | 5Y | 1020 | -1.0 | -0.001 ±0.041 | 0.993 | 18.3 |  |
| supertrend_ema200_trend@v7 | anytime_long | BTCUSD | H4 | 10Y | 1710 | -51.1 | -0.030 ±0.031 | 0.811 | 72.3 | ! |
| supertrend_ema200_trend@v7 | anytime_long | XAUUSD | H1 | 5Y | 1206 | +50.3 | +0.042 ±0.041 | 1.237 | 22.1 |  |
| supertrend_ema200_trend@v7 | anytime_long | XAUUSD | H1 | 10Y | 2392 | +37.2 | +0.016 ±0.029 | 1.083 | 56.7 |  |
| supertrend_ema200_trend@v7 | anytime_long | XAUUSD | H4 | 5Y | 782 | +28.4 | +0.036 ±0.039 | 1.308 | 14.2 |  |
| supertrend_ema200_trend@v7 | anytime_long | XAUUSD | H4 | 10Y | 1592 | +8.8 | +0.006 ±0.026 | 1.044 | 33.3 |  |
| supertrend_ema200_trend@v7 | anytime_short | BTCUSD | H1 | 5Y | 1384 | -53.6 | -0.039 ±0.032 | 0.811 | 78.5 |  |
| supertrend_ema200_trend@v7 | anytime_short | BTCUSD | H1 | 10Y | 2353 | -211.3 | -0.090 ±0.029 | 0.629 | 219.3 | ! |
| supertrend_ema200_trend@v7 | anytime_short | BTCUSD | H4 | 5Y | 1005 | -28.7 | -0.029 ±0.024 | 0.777 | 43.4 |  |
| supertrend_ema200_trend@v7 | anytime_short | BTCUSD | H4 | 10Y | 1697 | -112.4 | -0.066 ±0.022 | 0.587 | 118.0 | ! |
| supertrend_ema200_trend@v7 | anytime_short | XAUUSD | H1 | 5Y | 1264 | -54.0 | -0.043 ±0.030 | 0.773 | 67.6 |  |
| supertrend_ema200_trend@v7 | anytime_short | XAUUSD | H1 | 10Y | 2504 | -100.8 | -0.040 ±0.020 | 0.78 | 109.6 |  |
| supertrend_ema200_trend@v7 | anytime_short | XAUUSD | H4 | 5Y | 860 | -39.4 | -0.046 ±0.024 | 0.674 | 41.7 |  |
| supertrend_ema200_trend@v7 | anytime_short | XAUUSD | H4 | 10Y | 1708 | -67.9 | -0.040 ±0.017 | 0.708 | 72.5 |  |

Data warnings:
- supertrend_ema200_trend@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
