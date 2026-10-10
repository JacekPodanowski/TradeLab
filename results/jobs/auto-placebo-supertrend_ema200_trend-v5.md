# JOB auto-placebo-supertrend_ema200_trend-v5 | placebo | supertrend_ema200_trend@v5 | 2026-10-10 11:12 UTC | 16 runs in 184s
Q: Does supertrend_ema200_trend@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v5 | base | 5Y | 479 | +44.6 | +0.093 ±0.121 | screen ✓ |
| supertrend_ema200_trend@v5 | base | 10Y | 845 | +148.9 | +0.176 ±0.118 | screen ✓ |
| supertrend_ema200_trend@v5 | flip | 5Y | 479 | -30.2 | -0.063 ±0.075 |  |
| supertrend_ema200_trend@v5 | flip | 10Y | 844 | -128.0 | -0.152 ±0.058 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v5 | 5Y | 479 | +0.093 | -0.063 | +0.013 | +0.100 | 0.067 | no better than a random direction |
| supertrend_ema200_trend@v5 | 10Y | 844 (1 + 0 unpaired) | +0.178 | -0.152 | +0.014 | +0.091 | 0.002 | beats the placebo |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v5 | base | BTCUSD | H1 | 5Y | 182 | -3.8 | -0.021 ±0.209 | 0.963 | 21.0 |  |
| supertrend_ema200_trend@v5 | base | BTCUSD | H1 | 10Y | 279 | +59.6 | +0.214 ±0.244 | 1.37 | 21.0 | ! |
| supertrend_ema200_trend@v5 | base | BTCUSD | H4 | 5Y | 78 | +4.7 | +0.060 ±0.285 | 1.125 | 11.0 | n<100 |
| supertrend_ema200_trend@v5 | base | BTCUSD | H4 | 10Y | 128 | +36.3 | +0.283 ±0.344 | 1.508 | 11.0 | ! |
| supertrend_ema200_trend@v5 | base | XAUUSD | H1 | 5Y | 151 | +32.1 | +0.213 ±0.201 | 1.469 | 12.9 |  |
| supertrend_ema200_trend@v5 | base | XAUUSD | H1 | 10Y | 290 | +38.8 | +0.134 ±0.168 | 1.267 | 18.6 |  |
| supertrend_ema200_trend@v5 | base | XAUUSD | H4 | 5Y | 68 | +11.6 | +0.171 ±0.337 | 1.327 | 6.2 | n<100 |
| supertrend_ema200_trend@v5 | base | XAUUSD | H4 | 10Y | 148 | +14.2 | +0.096 ±0.214 | 1.193 | 7.4 |  |
| supertrend_ema200_trend@v5 | flip | BTCUSD | H1 | 5Y | 182 | +18.0 | +0.099 ±0.119 | 1.243 | 7.7 |  |
| supertrend_ema200_trend@v5 | flip | BTCUSD | H1 | 10Y | 278 | -29.0 | -0.104 ±0.103 | 0.804 | 49.1 | ! |
| supertrend_ema200_trend@v5 | flip | BTCUSD | H4 | 5Y | 78 | -19.0 | -0.244 ±0.180 | 0.592 | 21.3 | n<100 |
| supertrend_ema200_trend@v5 | flip | BTCUSD | H4 | 10Y | 128 | -46.2 | -0.361 ±0.145 | 0.456 | 48.4 | ! |
| supertrend_ema200_trend@v5 | flip | XAUUSD | H1 | 5Y | 151 | -21.9 | -0.145 ±0.135 | 0.738 | 23.5 |  |
| supertrend_ema200_trend@v5 | flip | XAUUSD | H1 | 10Y | 290 | -30.0 | -0.103 ±0.099 | 0.807 | 37.2 |  |
| supertrend_ema200_trend@v5 | flip | XAUUSD | H4 | 5Y | 68 | -7.3 | -0.108 ±0.199 | 0.797 | 11.1 | n<100 |
| supertrend_ema200_trend@v5 | flip | XAUUSD | H4 | 10Y | 148 | -22.8 | -0.154 ±0.132 | 0.719 | 25.5 |  |

Data warnings:
- supertrend_ema200_trend@v5|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v5|flip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v5|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
