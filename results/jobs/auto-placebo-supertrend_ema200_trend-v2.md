# JOB auto-placebo-supertrend_ema200_trend-v2 | placebo | supertrend_ema200_trend@v2 | 2026-10-07 11:16 UTC | 16 runs in 131s
Q: Does supertrend_ema200_trend@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v2 | base | 5Y | 755 | +57.9 | +0.077 ±0.068 | screen ✓ |
| supertrend_ema200_trend@v2 | base | 10Y | 1312 | +114.7 | +0.087 ±0.058 | screen ✓ |
| supertrend_ema200_trend@v2 | flip | 5Y | 755 | -61.4 | -0.081 ±0.043 |  |
| supertrend_ema200_trend@v2 | flip | 10Y | 1311 | -191.6 | -0.146 ±0.034 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v2 | 5Y | 755 | +0.077 | -0.081 | -0.001 | +0.051 | 0.011 | beats the placebo |
| supertrend_ema200_trend@v2 | 10Y | 1311 (1 + 0 unpaired) | +0.088 | -0.146 | -0.030 | +0.014 | 0.001 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v2 | base | BTCUSD | H1 | 5Y | 282 | +17.2 | +0.061 ±0.134 | 1.167 | 13.5 |  |
| supertrend_ema200_trend@v2 | base | BTCUSD | H1 | 10Y | 429 | +41.7 | +0.097 ±0.122 | 1.252 | 13.9 | ! |
| supertrend_ema200_trend@v2 | base | BTCUSD | H4 | 5Y | 118 | +2.6 | +0.022 ±0.142 | 1.07 | 10.8 |  |
| supertrend_ema200_trend@v2 | base | BTCUSD | H4 | 10Y | 182 | +21.2 | +0.116 ±0.161 | 1.325 | 10.8 | ! |
| supertrend_ema200_trend@v2 | base | XAUUSD | H1 | 5Y | 251 | +25.4 | +0.101 ±0.103 | 1.333 | 10.4 |  |
| supertrend_ema200_trend@v2 | base | XAUUSD | H1 | 10Y | 485 | +41.6 | +0.086 ±0.082 | 1.266 | 15.4 |  |
| supertrend_ema200_trend@v2 | base | XAUUSD | H4 | 5Y | 104 | +12.7 | +0.122 ±0.163 | 1.406 | 8.5 |  |
| supertrend_ema200_trend@v2 | base | XAUUSD | H4 | 10Y | 216 | +10.3 | +0.048 ±0.108 | 1.151 | 13.2 |  |
| supertrend_ema200_trend@v2 | flip | BTCUSD | H1 | 5Y | 282 | -12.9 | -0.046 ±0.071 | 0.866 | 19.3 |  |
| supertrend_ema200_trend@v2 | flip | BTCUSD | H1 | 10Y | 428 | -82.1 | -0.192 ±0.063 | 0.567 | 83.5 | ! |
| supertrend_ema200_trend@v2 | flip | BTCUSD | H4 | 5Y | 118 | -10.3 | -0.087 ±0.104 | 0.745 | 12.6 |  |
| supertrend_ema200_trend@v2 | flip | BTCUSD | H4 | 10Y | 182 | -42.1 | -0.232 ±0.092 | 0.476 | 44.0 | ! |
| supertrend_ema200_trend@v2 | flip | XAUUSD | H1 | 5Y | 251 | -27.3 | -0.109 ±0.078 | 0.718 | 29.0 |  |
| supertrend_ema200_trend@v2 | flip | XAUUSD | H1 | 10Y | 485 | -48.2 | -0.099 ±0.055 | 0.733 | 53.1 |  |
| supertrend_ema200_trend@v2 | flip | XAUUSD | H4 | 5Y | 104 | -10.9 | -0.104 ±0.117 | 0.716 | 15.3 |  |
| supertrend_ema200_trend@v2 | flip | XAUUSD | H4 | 10Y | 216 | -19.2 | -0.089 ±0.080 | 0.749 | 20.9 |  |

Data warnings:
- supertrend_ema200_trend@v2|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
