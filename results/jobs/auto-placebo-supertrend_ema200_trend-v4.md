# JOB auto-placebo-supertrend_ema200_trend-v4 | placebo | supertrend_ema200_trend@v4 | 2026-10-09 20:09 UTC | 16 runs in 180s
Q: Does supertrend_ema200_trend@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v4 | base | 5Y | 755 | +105.2 | +0.139 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v4 | base | 10Y | 1312 | +223.3 | +0.170 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v4 | flip | 5Y | 755 | -54.4 | -0.072 ±0.059 |  |
| supertrend_ema200_trend@v4 | flip | 10Y | 1311 | -192.1 | -0.147 ±0.046 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v4 | 5Y | 755 | +0.139 | -0.072 | +0.034 | +0.111 | 0.015 | beats the placebo |
| supertrend_ema200_trend@v4 | 10Y | 1311 (1 + 0 unpaired) | +0.171 | -0.146 | +0.011 | +0.075 | 0.001 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v4 | base | BTCUSD | H1 | 5Y | 282 | +45.7 | +0.162 ±0.217 | 1.297 | 19.2 |  |
| supertrend_ema200_trend@v4 | base | BTCUSD | H1 | 10Y | 429 | +96.2 | +0.224 ±0.199 | 1.388 | 20.8 | ! |
| supertrend_ema200_trend@v4 | base | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v4 | base | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v4 | base | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H1 | 10Y | 485 | +73.1 | +0.151 ±0.132 | 1.303 | 23.3 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.375 | 10.4 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H4 | 10Y | 216 | +19.3 | +0.089 ±0.174 | 1.181 | 16.7 |  |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H1 | 5Y | 282 | +5.0 | +0.018 ±0.096 | 1.039 | 13.4 |  |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H1 | 10Y | 428 | -64.5 | -0.151 ±0.082 | 0.729 | 74.5 | ! |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H4 | 5Y | 118 | -18.3 | -0.155 ±0.147 | 0.718 | 22.8 |  |
| supertrend_ema200_trend@v4 | flip | BTCUSD | H4 | 10Y | 182 | -52.8 | -0.290 ±0.122 | 0.536 | 56.0 | ! |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H1 | 5Y | 251 | -26.6 | -0.106 ±0.105 | 0.8 | 29.3 |  |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H1 | 10Y | 485 | -49.4 | -0.102 ±0.075 | 0.808 | 58.7 |  |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H4 | 5Y | 104 | -14.6 | -0.141 ±0.162 | 0.744 | 21.5 |  |
| supertrend_ema200_trend@v4 | flip | XAUUSD | H4 | 10Y | 216 | -25.5 | -0.118 ±0.111 | 0.778 | 28.5 |  |

Data warnings:
- supertrend_ema200_trend@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
