# JOB auto-placebo-supertrend_ema200_trend-v8 | placebo | supertrend_ema200_trend@v8 | 2026-10-14 00:48 UTC | 32 runs in 147s
Q: Does supertrend_ema200_trend@v8's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v8 | base | 5Y | 755 | +120.0 | +0.159 ±0.126 | screen ✓ |
| supertrend_ema200_trend@v8 | base | 10Y | 1312 | +238.8 | +0.182 ±0.107 | screen ✓ |
| supertrend_ema200_trend@v8 | flip | 5Y | 755 | -68.1 | -0.090 ±0.066 |  |
| supertrend_ema200_trend@v8 | flip | 10Y | 1310 | -210.4 | -0.161 ±0.051 |  |
| supertrend_ema200_trend@v8 | anytime_long | 5Y | 4425 | +88.1 | +0.020 ±0.026 | screen ✓ |
| supertrend_ema200_trend@v8 | anytime_long | 10Y | 8045 | -119.3 | -0.015 ±0.019 |  |
| supertrend_ema200_trend@v8 | anytime_short | 5Y | 4553 | -219.1 | -0.048 ±0.017 |  |
| supertrend_ema200_trend@v8 | anytime_short | 10Y | 8331 | -595.7 | -0.072 ±0.014 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v8 | 5Y | 755 | +0.159 | -0.090 | +0.033 | +0.120 | 0.012 | beats the placebo |
| supertrend_ema200_trend@v8 | 10Y | 1310 (2 + 0 unpaired) | +0.183 | -0.161 | +0.009 | +0.080 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v8 (timing) | 5Y | 755 | 8978 | +0.159 | -0.015 | -0.011 | +0.045 | 0.001 | beats any moment |
| supertrend_ema200_trend@v8 (timing) | 10Y | 1312 | 16376 | +0.182 | -0.044 | -0.043 | +0.000 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v8 | base | BTCUSD | H1 | 5Y | 282 | +48.2 | +0.171 ±0.246 | 1.281 | 20.7 |  |
| supertrend_ema200_trend@v8 | base | BTCUSD | H1 | 10Y | 429 | +100.3 | +0.234 ±0.227 | 1.361 | 25.1 | ! |
| supertrend_ema200_trend@v8 | base | BTCUSD | H4 | 5Y | 118 | +2.3 | +0.019 ±0.258 | 1.035 | 18.9 |  |
| supertrend_ema200_trend@v8 | base | BTCUSD | H4 | 10Y | 182 | +42.7 | +0.235 ±0.305 | 1.374 | 18.9 | ! |
| supertrend_ema200_trend@v8 | base | XAUUSD | H1 | 5Y | 251 | +46.2 | +0.184 ±0.191 | 1.335 | 26.5 |  |
| supertrend_ema200_trend@v8 | base | XAUUSD | H1 | 10Y | 485 | +78.6 | +0.162 ±0.150 | 1.289 | 26.5 |  |
| supertrend_ema200_trend@v8 | base | XAUUSD | H4 | 5Y | 104 | +23.3 | +0.224 ±0.302 | 1.429 | 12.5 |  |
| supertrend_ema200_trend@v8 | base | XAUUSD | H4 | 10Y | 216 | +17.1 | +0.079 ±0.199 | 1.14 | 21.7 |  |
| supertrend_ema200_trend@v8 | flip | BTCUSD | H1 | 5Y | 282 | -3.7 | -0.013 ±0.107 | 0.975 | 25.8 |  |
| supertrend_ema200_trend@v8 | flip | BTCUSD | H1 | 10Y | 427 | -75.8 | -0.178 ±0.090 | 0.713 | 89.5 | ! |
| supertrend_ema200_trend@v8 | flip | BTCUSD | H4 | 5Y | 118 | -15.8 | -0.134 ±0.163 | 0.773 | 21.4 |  |
| supertrend_ema200_trend@v8 | flip | BTCUSD | H4 | 10Y | 182 | -51.0 | -0.280 ±0.133 | 0.581 | 55.0 | ! |
| supertrend_ema200_trend@v8 | flip | XAUUSD | H1 | 5Y | 251 | -33.6 | -0.134 ±0.115 | 0.776 | 38.4 |  |
| supertrend_ema200_trend@v8 | flip | XAUUSD | H1 | 10Y | 485 | -60.0 | -0.124 ±0.083 | 0.791 | 73.7 |  |
| supertrend_ema200_trend@v8 | flip | XAUUSD | H4 | 5Y | 104 | -15.1 | -0.145 ±0.182 | 0.764 | 22.9 |  |
| supertrend_ema200_trend@v8 | flip | XAUUSD | H4 | 10Y | 216 | -23.7 | -0.110 ±0.124 | 0.813 | 24.8 |  |
| supertrend_ema200_trend@v8 | anytime_long | BTCUSD | H1 | 5Y | 1390 | +7.5 | +0.005 ±0.057 | 1.022 | 50.7 |  |
| supertrend_ema200_trend@v8 | anytime_long | BTCUSD | H1 | 10Y | 2310 | -106.3 | -0.046 ±0.044 | 0.837 | 151.6 | ! |
| supertrend_ema200_trend@v8 | anytime_long | BTCUSD | H4 | 5Y | 1032 | -8.7 | -0.008 ±0.048 | 0.95 | 23.9 |  |
| supertrend_ema200_trend@v8 | anytime_long | BTCUSD | H4 | 10Y | 1723 | -65.2 | -0.038 ±0.036 | 0.8 | 83.0 | ! |
| supertrend_ema200_trend@v8 | anytime_long | XAUUSD | H1 | 5Y | 1215 | +54.4 | +0.045 ±0.048 | 1.21 | 30.9 |  |
| supertrend_ema200_trend@v8 | anytime_long | XAUUSD | H1 | 10Y | 2408 | +43.2 | +0.018 ±0.035 | 1.081 | 64.3 |  |
| supertrend_ema200_trend@v8 | anytime_long | XAUUSD | H4 | 5Y | 788 | +34.8 | +0.044 ±0.046 | 1.313 | 16.0 |  |
| supertrend_ema200_trend@v8 | anytime_long | XAUUSD | H4 | 10Y | 1604 | +9.1 | +0.006 ±0.030 | 1.038 | 42.9 |  |
| supertrend_ema200_trend@v8 | anytime_short | BTCUSD | H1 | 5Y | 1393 | -65.8 | -0.047 ±0.037 | 0.806 | 89.0 |  |
| supertrend_ema200_trend@v8 | anytime_short | BTCUSD | H1 | 10Y | 2370 | -250.2 | -0.106 ±0.034 | 0.631 | 258.7 | ! |
| supertrend_ema200_trend@v8 | anytime_short | BTCUSD | H4 | 5Y | 1015 | -37.9 | -0.037 ±0.029 | 0.762 | 51.3 |  |
| supertrend_ema200_trend@v8 | anytime_short | BTCUSD | H4 | 10Y | 1707 | -136.5 | -0.080 ±0.026 | 0.581 | 142.2 | ! |
| supertrend_ema200_trend@v8 | anytime_short | XAUUSD | H1 | 5Y | 1274 | -67.3 | -0.053 ±0.035 | 0.764 | 82.1 |  |
| supertrend_ema200_trend@v8 | anytime_short | XAUUSD | H1 | 10Y | 2523 | -124.4 | -0.049 ±0.024 | 0.774 | 133.5 |  |
| supertrend_ema200_trend@v8 | anytime_short | XAUUSD | H4 | 5Y | 871 | -48.1 | -0.055 ±0.028 | 0.672 | 50.8 |  |
| supertrend_ema200_trend@v8 | anytime_short | XAUUSD | H4 | 10Y | 1731 | -84.6 | -0.049 ±0.020 | 0.702 | 89.3 |  |

Data warnings:
- supertrend_ema200_trend@v8|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
