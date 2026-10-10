# JOB auto-placebo-supertrend_ema200_trend-v3 | placebo | supertrend_ema200_trend@v3 | 2026-10-10 19:18 UTC | 16 runs in 0s
Q: Does supertrend_ema200_trend@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | 5Y | 0 | +0.0 | - | n<100 |
| supertrend_ema200_trend@v3 | base | 10Y | 0 | +0.0 | - | n<100 |
| supertrend_ema200_trend@v3 | flip | 5Y | 0 | +0.0 | - | n<100 |
| supertrend_ema200_trend@v3 | flip | 10Y | 0 | +0.0 | - | n<100 |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | 5Y | 0 | - | - | - | - | - | no trades to pair |
| supertrend_ema200_trend@v3 | 10Y | 0 | - | - | - | - | - | no trades to pair |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H4 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | BTCUSD | H4 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H4 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | flip | XAUUSD | H4 | 10Y | - | - | - | - | - | failed: missing |
