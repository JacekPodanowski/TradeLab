# JOB auto-placebo-supertrend_ema200_trend-v3 | placebo | supertrend_ema200_trend@v3 | 2026-10-07 12:36 UTC | 16 runs in 153s
Q: Does supertrend_ema200_trend@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | 5Y | 493 | +45.2 | +0.092 ±0.119 | screen ✓ |
| supertrend_ema200_trend@v3 | base | 10Y | 882 | +59.0 | +0.067 ±0.091 | screen ✓ |
| supertrend_ema200_trend@v3 | flip | 5Y | 576 | -78.2 | -0.136 ±0.063 |  |
| supertrend_ema200_trend@v3 | flip | 10Y | 1029 | -193.4 | -0.188 ±0.048 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | 5Y | 469 (24 + 107 unpaired) | +0.101 | -0.155 | -0.027 | +0.057 | 0.011 | beats the placebo |
| supertrend_ema200_trend@v3 | 10Y | 845 (37 + 184 unpaired) | +0.074 | -0.196 | -0.061 | +0.004 | 0.001 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 5Y | 153 | -8.0 | -0.052 ±0.266 | 0.908 | 18.0 |  |
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 10Y | 240 | -7.2 | -0.030 ±0.227 | 0.954 | 28.0 | ! |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 5Y | 118 | +2.6 | +0.022 ±0.142 | 1.07 | 10.8 |  |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 10Y | 182 | +21.2 | +0.116 ±0.161 | 1.325 | 10.8 | ! |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 5Y | 118 | +38.0 | +0.322 ±0.294 | 1.646 | 9.5 |  |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 10Y | 244 | +34.7 | +0.142 ±0.186 | 1.265 | 21.9 |  |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 5Y | 104 | +12.7 | +0.122 ±0.163 | 1.406 | 8.5 |  |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 10Y | 216 | +10.3 | +0.048 ±0.108 | 1.151 | 13.2 |  |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H1 | 5Y | 179 | -20.2 | -0.113 ±0.129 | 0.797 | 28.1 |  |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H1 | 10Y | 298 | -83.8 | -0.281 ±0.103 | 0.573 | 90.4 | ! |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H4 | 5Y | 118 | -10.3 | -0.087 ±0.104 | 0.745 | 12.6 |  |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H4 | 10Y | 182 | -42.1 | -0.232 ±0.092 | 0.476 | 44.0 | ! |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H1 | 5Y | 175 | -36.9 | -0.211 ±0.127 | 0.655 | 40.3 |  |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H1 | 10Y | 333 | -48.3 | -0.145 ±0.092 | 0.746 | 56.0 |  |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H4 | 5Y | 104 | -10.9 | -0.104 ±0.117 | 0.716 | 15.3 |  |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H4 | 10Y | 216 | -19.2 | -0.089 ±0.080 | 0.749 | 20.9 |  |

Data warnings:
- supertrend_ema200_trend@v3|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
