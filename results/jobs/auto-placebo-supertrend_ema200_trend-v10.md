# JOB auto-placebo-supertrend_ema200_trend-v10 | placebo | supertrend_ema200_trend@v10 | 2026-10-15 01:02 UTC | 32 runs in 148s
Q: Does supertrend_ema200_trend@v10's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v10 | base | 5Y | 915 | +168.7 | +0.184 ±0.092 | screen ✓ |
| supertrend_ema200_trend@v10 | base | 10Y | 1635 | +224.1 | +0.137 ±0.072 | screen ✓ |
| supertrend_ema200_trend@v10 | flip | 5Y | 914 | -104.6 | -0.114 ±0.049 |  |
| supertrend_ema200_trend@v10 | flip | 10Y | 1632 | -242.4 | -0.149 ±0.039 |  |
| supertrend_ema200_trend@v10 | anytime_long | 5Y | 4611 | +80.3 | +0.017 ±0.020 | screen ✓ |
| supertrend_ema200_trend@v10 | anytime_long | 10Y | 8393 | -106.0 | -0.013 ±0.015 |  |
| supertrend_ema200_trend@v10 | anytime_short | 5Y | 4715 | -141.9 | -0.030 ±0.015 |  |
| supertrend_ema200_trend@v10 | anytime_short | 10Y | 8651 | -503.7 | -0.058 ±0.011 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v10 | 5Y | 914 (1 + 0 unpaired) | +0.184 | -0.115 | +0.035 | +0.099 | 0.001 | beats the placebo |
| supertrend_ema200_trend@v10 | 10Y | 1632 (3 + 0 unpaired) | +0.136 | -0.149 | -0.005 | +0.044 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v10 (timing) | 5Y | 915 | 9326 | +0.184 | -0.007 | -0.004 | +0.039 | 0.001 | beats any moment |
| supertrend_ema200_trend@v10 (timing) | 10Y | 1635 | 17044 | +0.137 | -0.036 | -0.034 | -0.004 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v10 | base | BTCUSD | H1 | 5Y | 326 | +83.4 | +0.256 ±0.183 | 1.571 | 14.4 |  |
| supertrend_ema200_trend@v10 | base | BTCUSD | H1 | 10Y | 530 | +89.9 | +0.170 ±0.146 | 1.312 | 45.5 | ! |
| supertrend_ema200_trend@v10 | base | BTCUSD | H4 | 5Y | 142 | +12.8 | +0.090 ±0.222 | 1.197 | 14.0 |  |
| supertrend_ema200_trend@v10 | base | BTCUSD | H4 | 10Y | 224 | +50.1 | +0.224 ±0.236 | 1.444 | 14.0 | ! |
| supertrend_ema200_trend@v10 | base | XAUUSD | H1 | 5Y | 323 | +47.3 | +0.146 ±0.137 | 1.335 | 22.5 |  |
| supertrend_ema200_trend@v10 | base | XAUUSD | H1 | 10Y | 623 | +54.6 | +0.088 ±0.098 | 1.189 | 31.5 |  |
| supertrend_ema200_trend@v10 | base | XAUUSD | H4 | 5Y | 124 | +25.3 | +0.204 ±0.205 | 1.552 | 10.5 |  |
| supertrend_ema200_trend@v10 | base | XAUUSD | H4 | 10Y | 258 | +29.4 | +0.114 ±0.147 | 1.279 | 12.8 |  |
| supertrend_ema200_trend@v10 | flip | BTCUSD | H1 | 5Y | 325 | -24.1 | -0.074 ±0.084 | 0.84 | 37.7 |  |
| supertrend_ema200_trend@v10 | flip | BTCUSD | H1 | 10Y | 527 | -83.2 | -0.158 ±0.074 | 0.702 | 91.1 | ! |
| supertrend_ema200_trend@v10 | flip | BTCUSD | H4 | 5Y | 142 | -15.6 | -0.110 ±0.125 | 0.77 | 16.3 |  |
| supertrend_ema200_trend@v10 | flip | BTCUSD | H4 | 10Y | 224 | -51.0 | -0.228 ±0.100 | 0.577 | 51.4 | ! |
| supertrend_ema200_trend@v10 | flip | XAUUSD | H1 | 5Y | 323 | -37.1 | -0.115 ±0.084 | 0.764 | 43.8 |  |
| supertrend_ema200_trend@v10 | flip | XAUUSD | H1 | 10Y | 623 | -63.2 | -0.102 ±0.061 | 0.789 | 69.5 |  |
| supertrend_ema200_trend@v10 | flip | XAUUSD | H4 | 5Y | 124 | -27.8 | -0.224 ±0.127 | 0.57 | 29.1 |  |
| supertrend_ema200_trend@v10 | flip | XAUUSD | H4 | 10Y | 258 | -45.0 | -0.174 ±0.089 | 0.647 | 47.4 |  |
| supertrend_ema200_trend@v10 | anytime_long | BTCUSD | H1 | 5Y | 1460 | +6.7 | +0.005 ±0.042 | 1.023 | 31.9 |  |
| supertrend_ema200_trend@v10 | anytime_long | BTCUSD | H1 | 10Y | 2430 | -100.0 | -0.041 ±0.033 | 0.823 | 133.8 | ! |
| supertrend_ema200_trend@v10 | anytime_long | BTCUSD | H4 | 5Y | 1055 | -5.1 | -0.005 ±0.041 | 0.966 | 23.7 |  |
| supertrend_ema200_trend@v10 | anytime_long | BTCUSD | H4 | 10Y | 1715 | -53.7 | -0.031 ±0.032 | 0.81 | 70.6 | ! |
| supertrend_ema200_trend@v10 | anytime_long | XAUUSD | H1 | 5Y | 1278 | +41.7 | +0.033 ±0.036 | 1.191 | 24.5 |  |
| supertrend_ema200_trend@v10 | anytime_long | XAUUSD | H1 | 10Y | 2527 | +26.3 | +0.010 ±0.026 | 1.057 | 50.9 |  |
| supertrend_ema200_trend@v10 | anytime_long | XAUUSD | H4 | 5Y | 818 | +36.9 | +0.045 ±0.039 | 1.384 | 12.9 |  |
| supertrend_ema200_trend@v10 | anytime_long | XAUUSD | H4 | 10Y | 1721 | +21.4 | +0.012 ±0.025 | 1.104 | 33.6 |  |
| supertrend_ema200_trend@v10 | anytime_short | BTCUSD | H1 | 5Y | 1447 | -18.6 | -0.013 ±0.033 | 0.934 | 54.7 |  |
| supertrend_ema200_trend@v10 | anytime_short | BTCUSD | H1 | 10Y | 2474 | -197.5 | -0.080 ±0.025 | 0.661 | 205.8 | ! |
| supertrend_ema200_trend@v10 | anytime_short | BTCUSD | H4 | 5Y | 1046 | -30.3 | -0.029 ±0.024 | 0.787 | 42.5 |  |
| supertrend_ema200_trend@v10 | anytime_short | BTCUSD | H4 | 10Y | 1813 | -113.7 | -0.063 ±0.023 | 0.615 | 122.6 | ! |
| supertrend_ema200_trend@v10 | anytime_short | XAUUSD | H1 | 5Y | 1331 | -57.4 | -0.043 ±0.029 | 0.774 | 65.9 |  |
| supertrend_ema200_trend@v10 | anytime_short | XAUUSD | H1 | 10Y | 2639 | -126.1 | -0.048 ±0.020 | 0.747 | 134.7 |  |
| supertrend_ema200_trend@v10 | anytime_short | XAUUSD | H4 | 5Y | 891 | -35.5 | -0.040 ±0.024 | 0.71 | 37.8 |  |
| supertrend_ema200_trend@v10 | anytime_short | XAUUSD | H4 | 10Y | 1725 | -66.3 | -0.038 ±0.017 | 0.726 | 72.0 |  |

Data warnings:
- supertrend_ema200_trend@v10|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
