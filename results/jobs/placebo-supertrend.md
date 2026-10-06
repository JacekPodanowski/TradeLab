# JOB placebo-supertrend | placebo | supertrend_ema200_trend@v1 | 2026-10-06 21:17 UTC | 16 runs in 171s
Q: Does supertrend_ema200_trend's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v1 | base | 5Y | 1004 | +36.0 | +0.036 ±0.054 | screen ✓ |
| supertrend_ema200_trend@v1 | base | 10Y | 1754 | +69.6 | +0.040 ±0.046 | screen ✓ |
| supertrend_ema200_trend@v1 | flip | 5Y | 1004 | -63.2 | -0.063 ±0.038 |  |
| supertrend_ema200_trend@v1 | flip | 10Y | 1753 | -229.8 | -0.131 ±0.030 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v1 | 5Y | 1004 | +0.036 | -0.063 | -0.013 | +0.030 | 0.030 | beats the placebo |
| supertrend_ema200_trend@v1 | 10Y | 1753 (1 + 0 unpaired) | +0.040 | -0.131 | -0.046 | -0.009 | 0.001 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v1 | base | BTCUSD | H1 | 5Y | 406 | +3.7 | +0.009 ±0.097 | 1.025 | 30.4 |  |
| supertrend_ema200_trend@v1 | base | BTCUSD | H1 | 10Y | 643 | +14.4 | +0.022 ±0.087 | 1.056 | 39.4 | ! |
| supertrend_ema200_trend@v1 | base | BTCUSD | H4 | 5Y | 118 | +2.6 | +0.022 ±0.142 | 1.07 | 10.8 |  |
| supertrend_ema200_trend@v1 | base | BTCUSD | H4 | 10Y | 182 | +21.2 | +0.116 ±0.161 | 1.325 | 10.8 | ! |
| supertrend_ema200_trend@v1 | base | XAUUSD | H1 | 5Y | 376 | +17.0 | +0.045 ±0.078 | 1.144 | 13.2 |  |
| supertrend_ema200_trend@v1 | base | XAUUSD | H1 | 10Y | 713 | +23.8 | +0.033 ±0.061 | 1.103 | 19.7 |  |
| supertrend_ema200_trend@v1 | base | XAUUSD | H4 | 5Y | 104 | +12.7 | +0.122 ±0.163 | 1.406 | 8.5 |  |
| supertrend_ema200_trend@v1 | base | XAUUSD | H4 | 10Y | 216 | +10.3 | +0.048 ±0.108 | 1.151 | 13.2 |  |
| supertrend_ema200_trend@v1 | flip | BTCUSD | H1 | 5Y | 406 | -7.2 | -0.018 ±0.059 | 0.946 | 21.9 |  |
| supertrend_ema200_trend@v1 | flip | BTCUSD | H1 | 10Y | 642 | -106.8 | -0.166 ±0.053 | 0.61 | 109.1 | ! |
| supertrend_ema200_trend@v1 | flip | BTCUSD | H4 | 5Y | 118 | -10.3 | -0.087 ±0.104 | 0.745 | 12.6 |  |
| supertrend_ema200_trend@v1 | flip | BTCUSD | H4 | 10Y | 182 | -42.1 | -0.232 ±0.092 | 0.476 | 44.0 | ! |
| supertrend_ema200_trend@v1 | flip | XAUUSD | H1 | 5Y | 376 | -34.9 | -0.093 ±0.063 | 0.751 | 37.1 |  |
| supertrend_ema200_trend@v1 | flip | XAUUSD | H1 | 10Y | 713 | -61.6 | -0.086 ±0.045 | 0.76 | 67.7 |  |
| supertrend_ema200_trend@v1 | flip | XAUUSD | H4 | 5Y | 104 | -10.9 | -0.104 ±0.117 | 0.716 | 15.3 |  |
| supertrend_ema200_trend@v1 | flip | XAUUSD | H4 | 10Y | 216 | -19.2 | -0.089 ±0.080 | 0.749 | 20.9 |  |

Data warnings:
- supertrend_ema200_trend@v1|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
