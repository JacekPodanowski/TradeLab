# JOB auto-placebo-supertrend_ema200_trend-v6 | placebo | supertrend_ema200_trend@v6 | 2026-10-11 17:26 UTC | 32 runs in 357s
Q: Does supertrend_ema200_trend@v6's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v6 | base | 5Y | 596 | +95.3 | +0.160 ±0.127 | screen ✓ |
| supertrend_ema200_trend@v6 | base | 10Y | 1033 | +187.0 | +0.181 ±0.108 | screen ✓ |
| supertrend_ema200_trend@v6 | flip | 5Y | 596 | -50.4 | -0.085 ±0.067 |  |
| supertrend_ema200_trend@v6 | flip | 10Y | 1033 | -155.5 | -0.150 ±0.052 |  |
| supertrend_ema200_trend@v6 | anytime_long | 5Y | 4387 | +77.6 | +0.018 ±0.022 | screen ✓ |
| supertrend_ema200_trend@v6 | anytime_long | 10Y | 7985 | -99.6 | -0.012 ±0.016 |  |
| supertrend_ema200_trend@v6 | anytime_short | 5Y | 4513 | -174.4 | -0.039 ±0.015 |  |
| supertrend_ema200_trend@v6 | anytime_short | 10Y | 8262 | -490.7 | -0.059 ±0.012 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v6 | 5Y | 596 | +0.160 | -0.085 | +0.037 | +0.125 | 0.013 | beats the placebo |
| supertrend_ema200_trend@v6 | 10Y | 1033 | +0.181 | -0.150 | +0.016 | +0.087 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v6 (timing) | 5Y | 596 | 8900 | +0.160 | -0.011 | -0.008 | +0.047 | 0.001 | beats any moment |
| supertrend_ema200_trend@v6 (timing) | 10Y | 1033 | 16247 | +0.181 | -0.036 | -0.036 | +0.004 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v6 | base | BTCUSD | H1 | 5Y | 237 | +38.7 | +0.163 ±0.249 | 1.293 | 17.9 |  |
| supertrend_ema200_trend@v6 | base | BTCUSD | H1 | 10Y | 362 | +96.5 | +0.267 ±0.229 | 1.46 | 19.2 | ! |
| supertrend_ema200_trend@v6 | base | BTCUSD | H4 | 5Y | 80 | -6.7 | -0.083 ±0.231 | 0.84 | 15.5 | n<100 |
| supertrend_ema200_trend@v6 | base | BTCUSD | H4 | 10Y | 128 | +6.2 | +0.048 ±0.268 | 1.083 | 15.5 | ! |
| supertrend_ema200_trend@v6 | base | XAUUSD | H1 | 5Y | 208 | +44.1 | +0.212 ±0.181 | 1.459 | 17.2 |  |
| supertrend_ema200_trend@v6 | base | XAUUSD | H1 | 10Y | 394 | +65.6 | +0.166 ±0.147 | 1.335 | 20.8 |  |
| supertrend_ema200_trend@v6 | base | XAUUSD | H4 | 5Y | 71 | +19.1 | +0.270 ±0.317 | 1.588 | 7.5 | n<100 |
| supertrend_ema200_trend@v6 | base | XAUUSD | H4 | 10Y | 149 | +18.8 | +0.126 ±0.213 | 1.26 | 10.8 |  |
| supertrend_ema200_trend@v6 | flip | BTCUSD | H1 | 5Y | 237 | +10.4 | +0.044 ±0.105 | 1.1 | 10.3 |  |
| supertrend_ema200_trend@v6 | flip | BTCUSD | H1 | 10Y | 362 | -49.1 | -0.136 ±0.091 | 0.755 | 61.0 | ! |
| supertrend_ema200_trend@v6 | flip | BTCUSD | H4 | 5Y | 80 | -13.4 | -0.167 ±0.176 | 0.694 | 15.5 | n<100 |
| supertrend_ema200_trend@v6 | flip | BTCUSD | H4 | 10Y | 128 | -38.8 | -0.303 ±0.143 | 0.511 | 40.9 | ! |
| supertrend_ema200_trend@v6 | flip | XAUUSD | H1 | 5Y | 208 | -32.7 | -0.157 ±0.113 | 0.716 | 35.8 |  |
| supertrend_ema200_trend@v6 | flip | XAUUSD | H1 | 10Y | 394 | -43.4 | -0.110 ±0.083 | 0.793 | 49.7 |  |
| supertrend_ema200_trend@v6 | flip | XAUUSD | H4 | 5Y | 71 | -14.8 | -0.208 ±0.198 | 0.65 | 18.1 | n<100 |
| supertrend_ema200_trend@v6 | flip | XAUUSD | H4 | 10Y | 149 | -24.2 | -0.162 ±0.133 | 0.708 | 25.8 |  |
| supertrend_ema200_trend@v6 | anytime_long | BTCUSD | H1 | 5Y | 1379 | +0.9 | +0.001 ±0.049 | 1.003 | 45.6 |  |
| supertrend_ema200_trend@v6 | anytime_long | BTCUSD | H1 | 10Y | 2291 | -92.4 | -0.040 ±0.038 | 0.835 | 132.9 | ! |
| supertrend_ema200_trend@v6 | anytime_long | BTCUSD | H4 | 5Y | 1020 | -1.0 | -0.001 ±0.041 | 0.993 | 18.3 |  |
| supertrend_ema200_trend@v6 | anytime_long | BTCUSD | H4 | 10Y | 1710 | -51.1 | -0.030 ±0.031 | 0.811 | 72.3 | ! |
| supertrend_ema200_trend@v6 | anytime_long | XAUUSD | H1 | 5Y | 1206 | +48.9 | +0.041 ±0.041 | 1.229 | 22.1 |  |
| supertrend_ema200_trend@v6 | anytime_long | XAUUSD | H1 | 10Y | 2392 | +35.7 | +0.015 ±0.029 | 1.08 | 56.7 |  |
| supertrend_ema200_trend@v6 | anytime_long | XAUUSD | H4 | 5Y | 782 | +28.8 | +0.037 ±0.039 | 1.312 | 14.2 |  |
| supertrend_ema200_trend@v6 | anytime_long | XAUUSD | H4 | 10Y | 1592 | +8.1 | +0.005 ±0.026 | 1.041 | 34.3 |  |
| supertrend_ema200_trend@v6 | anytime_short | BTCUSD | H1 | 5Y | 1384 | -52.0 | -0.038 ±0.032 | 0.817 | 77.9 |  |
| supertrend_ema200_trend@v6 | anytime_short | BTCUSD | H1 | 10Y | 2353 | -209.7 | -0.089 ±0.029 | 0.632 | 218.3 | ! |
| supertrend_ema200_trend@v6 | anytime_short | BTCUSD | H4 | 5Y | 1005 | -28.7 | -0.029 ±0.024 | 0.777 | 43.4 |  |
| supertrend_ema200_trend@v6 | anytime_short | BTCUSD | H4 | 10Y | 1697 | -112.2 | -0.066 ±0.022 | 0.587 | 117.9 | ! |
| supertrend_ema200_trend@v6 | anytime_short | XAUUSD | H1 | 5Y | 1264 | -54.3 | -0.043 ±0.030 | 0.772 | 67.9 |  |
| supertrend_ema200_trend@v6 | anytime_short | XAUUSD | H1 | 10Y | 2504 | -100.9 | -0.040 ±0.020 | 0.78 | 109.8 |  |
| supertrend_ema200_trend@v6 | anytime_short | XAUUSD | H4 | 5Y | 860 | -39.4 | -0.046 ±0.024 | 0.674 | 41.7 |  |
| supertrend_ema200_trend@v6 | anytime_short | XAUUSD | H4 | 10Y | 1708 | -67.9 | -0.040 ±0.017 | 0.708 | 72.5 |  |

Data warnings:
- supertrend_ema200_trend@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
