# JOB auto-placebo-supertrend_ema200_trend-v9 | placebo | supertrend_ema200_trend@v9 | 2026-10-14 12:42 UTC | 32 runs in 132s
Q: Does supertrend_ema200_trend@v9's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v9 | flip | 5Y | 1201 | -131.4 | -0.109 ±0.040 |  |
| supertrend_ema200_trend@v9 | flip | 10Y | 2134 | -309.3 | -0.145 ±0.031 |  |
| supertrend_ema200_trend@v9 | anytime_long | 5Y | 4889 | +46.6 | +0.010 ±0.017 | screen ✓ |
| supertrend_ema200_trend@v9 | anytime_long | 10Y | 8871 | -173.1 | -0.020 ±0.013 |  |
| supertrend_ema200_trend@v9 | anytime_short | 5Y | 5050 | -161.9 | -0.032 ±0.013 |  |
| supertrend_ema200_trend@v9 | anytime_short | 10Y | 9188 | -509.8 | -0.055 ±0.010 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | 5Y | 1201 (1 + 0 unpaired) | +0.123 | -0.109 | +0.008 | +0.054 | 0.001 | beats the placebo |
| supertrend_ema200_trend@v9 | 10Y | 2133 (2 + 1 unpaired) | +0.110 | -0.145 | -0.017 | +0.021 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 (timing) | 5Y | 1202 | 9939 | +0.123 | -0.012 | -0.008 | +0.023 | 0.001 | beats any moment |
| supertrend_ema200_trend@v9 (timing) | 10Y | 2135 | 18059 | +0.110 | -0.038 | -0.036 | -0.013 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | flip | BTCUSD | H1 | 5Y | 420 | -57.8 | -0.138 ±0.069 | 0.707 | 58.2 |  |
| supertrend_ema200_trend@v9 | flip | BTCUSD | H1 | 10Y | 683 | -141.9 | -0.208 ±0.059 | 0.6 | 141.9 | ! |
| supertrend_ema200_trend@v9 | flip | BTCUSD | H4 | 5Y | 189 | -19.3 | -0.102 ±0.098 | 0.757 | 21.3 |  |
| supertrend_ema200_trend@v9 | flip | BTCUSD | H4 | 10Y | 297 | -66.3 | -0.223 ±0.080 | 0.547 | 67.1 | ! |
| supertrend_ema200_trend@v9 | flip | XAUUSD | H1 | 5Y | 411 | -35.4 | -0.086 ±0.068 | 0.796 | 43.4 |  |
| supertrend_ema200_trend@v9 | flip | XAUUSD | H1 | 10Y | 817 | -64.0 | -0.078 ±0.049 | 0.815 | 69.5 |  |
| supertrend_ema200_trend@v9 | flip | XAUUSD | H4 | 5Y | 181 | -18.9 | -0.104 ±0.099 | 0.754 | 23.2 |  |
| supertrend_ema200_trend@v9 | flip | XAUUSD | H4 | 10Y | 337 | -37.1 | -0.110 ±0.073 | 0.744 | 40.8 |  |
| supertrend_ema200_trend@v9 | anytime_long | BTCUSD | H1 | 5Y | 1534 | -5.9 | -0.004 ±0.034 | 0.98 | 31.4 |  |
| supertrend_ema200_trend@v9 | anytime_long | BTCUSD | H1 | 10Y | 2562 | -112.9 | -0.044 ±0.028 | 0.806 | 145.2 | ! |
| supertrend_ema200_trend@v9 | anytime_long | BTCUSD | H4 | 5Y | 1119 | -1.3 | -0.001 ±0.037 | 0.992 | 24.0 |  |
| supertrend_ema200_trend@v9 | anytime_long | BTCUSD | H4 | 10Y | 1794 | -61.1 | -0.034 ±0.029 | 0.793 | 80.3 | ! |
| supertrend_ema200_trend@v9 | anytime_long | XAUUSD | H1 | 5Y | 1359 | +16.8 | +0.012 ±0.028 | 1.074 | 28.5 |  |
| supertrend_ema200_trend@v9 | anytime_long | XAUUSD | H1 | 10Y | 2691 | -28.7 | -0.011 ±0.021 | 0.94 | 72.3 |  |
| supertrend_ema200_trend@v9 | anytime_long | XAUUSD | H4 | 5Y | 877 | +37.0 | +0.042 ±0.038 | 1.331 | 14.3 |  |
| supertrend_ema200_trend@v9 | anytime_long | XAUUSD | H4 | 10Y | 1824 | +29.5 | +0.016 ±0.024 | 1.131 | 28.6 |  |
| supertrend_ema200_trend@v9 | anytime_short | BTCUSD | H1 | 5Y | 1531 | -18.8 | -0.012 ±0.030 | 0.935 | 47.0 |  |
| supertrend_ema200_trend@v9 | anytime_short | BTCUSD | H1 | 10Y | 2615 | -182.5 | -0.070 ±0.024 | 0.69 | 197.1 | ! |
| supertrend_ema200_trend@v9 | anytime_short | BTCUSD | H4 | 5Y | 1142 | -31.7 | -0.028 ±0.023 | 0.797 | 47.2 |  |
| supertrend_ema200_trend@v9 | anytime_short | BTCUSD | H4 | 10Y | 1960 | -123.6 | -0.063 ±0.021 | 0.609 | 135.9 | ! |
| supertrend_ema200_trend@v9 | anytime_short | XAUUSD | H1 | 5Y | 1389 | -73.2 | -0.053 ±0.025 | 0.71 | 75.9 |  |
| supertrend_ema200_trend@v9 | anytime_short | XAUUSD | H1 | 10Y | 2758 | -141.2 | -0.051 ±0.018 | 0.718 | 144.1 |  |
| supertrend_ema200_trend@v9 | anytime_short | XAUUSD | H4 | 5Y | 988 | -38.2 | -0.039 ±0.021 | 0.709 | 42.0 |  |
| supertrend_ema200_trend@v9 | anytime_short | XAUUSD | H4 | 10Y | 1855 | -62.3 | -0.034 ±0.017 | 0.756 | 69.2 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|anytime_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|anytime_short|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
