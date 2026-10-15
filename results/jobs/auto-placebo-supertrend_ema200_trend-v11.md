# JOB auto-placebo-supertrend_ema200_trend-v11 | placebo | supertrend_ema200_trend@v11 | 2026-10-15 12:39 UTC | 32 runs in 125s
Q: Does supertrend_ema200_trend@v11's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v11 | base | 5Y | 381 | +89.2 | +0.234 ±0.147 | screen ✓ |
| supertrend_ema200_trend@v11 | base | 10Y | 707 | +143.6 | +0.203 ±0.113 | screen ✓ |
| supertrend_ema200_trend@v11 | flip | 5Y | 381 | -45.1 | -0.118 ±0.074 |  |
| supertrend_ema200_trend@v11 | flip | 10Y | 706 | -139.9 | -0.198 ±0.059 |  |
| supertrend_ema200_trend@v11 | anytime_long | 5Y | 2604 | +1.8 | +0.001 ±0.026 |  |
| supertrend_ema200_trend@v11 | anytime_long | 10Y | 4758 | -137.0 | -0.029 ±0.021 |  |
| supertrend_ema200_trend@v11 | anytime_short | 5Y | 2655 | -51.4 | -0.019 ±0.022 |  |
| supertrend_ema200_trend@v11 | anytime_short | 10Y | 4920 | -292.1 | -0.059 ±0.016 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v11 | 5Y | 381 | +0.234 | -0.118 | +0.058 | +0.153 | 0.002 | beats the placebo |
| supertrend_ema200_trend@v11 | 10Y | 706 (1 + 0 unpaired) | +0.204 | -0.198 | +0.003 | +0.080 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v11 (timing) | 5Y | 381 | 5259 | +0.234 | -0.009 | -0.011 | +0.054 | 0.001 | beats any moment |
| supertrend_ema200_trend@v11 (timing) | 10Y | 707 | 9678 | +0.203 | -0.044 | -0.049 | +0.000 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v11 | base | BTCUSD | H1 | 5Y | 162 | +50.7 | +0.313 ±0.261 | 1.746 | 8.5 |  |
| supertrend_ema200_trend@v11 | base | BTCUSD | H1 | 10Y | 277 | +58.2 | +0.210 ±0.200 | 1.426 | 29.4 | ! |
| supertrend_ema200_trend@v11 | base | BTCUSD | H4 | 5Y | 63 | +3.6 | +0.057 ±0.345 | 1.126 | 8.7 | n<100 |
| supertrend_ema200_trend@v11 | base | BTCUSD | H4 | 10Y | 113 | +30.0 | +0.265 ±0.342 | 1.567 | 8.7 | ! |
| supertrend_ema200_trend@v11 | base | XAUUSD | H1 | 5Y | 113 | +38.1 | +0.337 ±0.250 | 1.837 | 8.0 |  |
| supertrend_ema200_trend@v11 | base | XAUUSD | H1 | 10Y | 239 | +47.4 | +0.198 ±0.148 | 1.498 | 15.2 |  |
| supertrend_ema200_trend@v11 | base | XAUUSD | H4 | 5Y | 43 | -3.1 | -0.073 ±0.207 | 0.813 | 6.3 | n<100 |
| supertrend_ema200_trend@v11 | base | XAUUSD | H4 | 10Y | 78 | +8.0 | +0.103 ±0.319 | 1.251 | 10.4 | n<100 |
| supertrend_ema200_trend@v11 | flip | BTCUSD | H1 | 5Y | 162 | -26.4 | -0.163 ±0.115 | 0.673 | 30.5 |  |
| supertrend_ema200_trend@v11 | flip | BTCUSD | H1 | 10Y | 276 | -67.3 | -0.244 ±0.104 | 0.571 | 71.1 | ! |
| supertrend_ema200_trend@v11 | flip | BTCUSD | H4 | 5Y | 63 | -1.1 | -0.017 ±0.170 | 0.953 | 8.2 | n<100 |
| supertrend_ema200_trend@v11 | flip | BTCUSD | H4 | 10Y | 113 | -31.3 | -0.277 ±0.139 | 0.495 | 37.5 | ! |
| supertrend_ema200_trend@v11 | flip | XAUUSD | H1 | 5Y | 113 | -13.1 | -0.116 ±0.140 | 0.763 | 19.8 |  |
| supertrend_ema200_trend@v11 | flip | XAUUSD | H1 | 10Y | 239 | -36.9 | -0.155 ±0.094 | 0.687 | 37.9 |  |
| supertrend_ema200_trend@v11 | flip | XAUUSD | H4 | 5Y | 43 | -4.5 | -0.104 ±0.227 | 0.779 | 7.0 | n<100 |
| supertrend_ema200_trend@v11 | flip | XAUUSD | H4 | 10Y | 78 | -4.4 | -0.057 ±0.156 | 0.861 | 10.5 | n<100 |
| supertrend_ema200_trend@v11 | anytime_long | BTCUSD | H1 | 5Y | 904 | -5.7 | -0.006 ±0.048 | 0.97 | 34.3 |  |
| supertrend_ema200_trend@v11 | anytime_long | BTCUSD | H1 | 10Y | 1520 | -67.2 | -0.044 ±0.041 | 0.83 | 105.9 | ! |
| supertrend_ema200_trend@v11 | anytime_long | BTCUSD | H4 | 5Y | 525 | +11.7 | +0.022 ±0.069 | 1.139 | 16.7 |  |
| supertrend_ema200_trend@v11 | anytime_long | BTCUSD | H4 | 10Y | 881 | -18.1 | -0.021 ±0.053 | 0.895 | 48.1 | ! |
| supertrend_ema200_trend@v11 | anytime_long | XAUUSD | H1 | 5Y | 806 | -16.3 | -0.020 ±0.037 | 0.901 | 44.5 |  |
| supertrend_ema200_trend@v11 | anytime_long | XAUUSD | H1 | 10Y | 1609 | -65.9 | -0.041 ±0.028 | 0.81 | 88.7 |  |
| supertrend_ema200_trend@v11 | anytime_long | XAUUSD | H4 | 5Y | 369 | +12.2 | +0.033 ±0.066 | 1.213 | 17.2 |  |
| supertrend_ema200_trend@v11 | anytime_long | XAUUSD | H4 | 10Y | 748 | +14.3 | +0.019 ±0.049 | 1.124 | 21.8 |  |
| supertrend_ema200_trend@v11 | anytime_short | BTCUSD | H1 | 5Y | 890 | +12.3 | +0.014 ±0.047 | 1.071 | 26.9 |  |
| supertrend_ema200_trend@v11 | anytime_short | BTCUSD | H1 | 10Y | 1535 | -109.6 | -0.071 ±0.035 | 0.712 | 126.7 | ! |
| supertrend_ema200_trend@v11 | anytime_short | BTCUSD | H4 | 5Y | 536 | -17.0 | -0.032 ±0.038 | 0.801 | 24.9 |  |
| supertrend_ema200_trend@v11 | anytime_short | BTCUSD | H4 | 10Y | 936 | -70.8 | -0.076 ±0.039 | 0.616 | 73.1 | ! |
| supertrend_ema200_trend@v11 | anytime_short | XAUUSD | H1 | 5Y | 823 | -34.7 | -0.042 ±0.037 | 0.785 | 44.3 |  |
| supertrend_ema200_trend@v11 | anytime_short | XAUUSD | H1 | 10Y | 1649 | -94.9 | -0.058 ±0.025 | 0.718 | 96.0 |  |
| supertrend_ema200_trend@v11 | anytime_short | XAUUSD | H4 | 5Y | 406 | -12.0 | -0.030 ±0.039 | 0.799 | 17.2 |  |
| supertrend_ema200_trend@v11 | anytime_short | XAUUSD | H4 | 10Y | 800 | -16.8 | -0.021 ±0.031 | 0.863 | 27.0 |  |

Data warnings:
- supertrend_ema200_trend@v11|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
