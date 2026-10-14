# JOB auto-placebo-stoch_daily_breakout_xauusd_h1-v1 | placebo | stoch_daily_breakout_xauusd_h1@v1 | 2026-10-14 00:57 UTC | 8 runs in 33s
Q: Does stoch_daily_breakout_xauusd_h1@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | base | 5Y | 344 | +18.4 | +0.054 ±0.068 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | base | 10Y | 659 | +10.1 | +0.015 ±0.047 |  |
| stoch_daily_breakout_xauusd_h1@v1 | flip | 5Y | 344 | -37.1 | -0.108 ±0.070 |  |
| stoch_daily_breakout_xauusd_h1@v1 | flip | 10Y | 659 | -62.1 | -0.094 ±0.049 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_long | 5Y | 549 | +36.5 | +0.066 ±0.058 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_long | 10Y | 987 | +20.2 | +0.020 ±0.042 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_short | 5Y | 547 | -63.5 | -0.116 ±0.058 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_short | 10Y | 983 | -88.0 | -0.090 ±0.042 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | 5Y | 321 (23 + 23 unpaired) | +0.055 | -0.109 | -0.026 | +0.042 | 0.025 | beats the placebo |
| stoch_daily_breakout_xauusd_h1@v1 | 10Y | 610 (49 + 49 unpaired) | +0.014 | -0.092 | -0.040 | +0.010 | 0.039 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 (timing) | 5Y | 344 | 1096 | +0.053 | -0.025 | -0.007 | +0.053 | 0.051 | no better than any moment its filters allow |
| stoch_daily_breakout_xauusd_h1@v1 (timing) | 10Y | 659 | 1970 | +0.015 | -0.034 | -0.026 | +0.017 | 0.056 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | base | XAUUSD | H1 | 5Y | 344 | +18.4 | +0.054 ±0.068 | 1.17 | 12.8 |  |
| stoch_daily_breakout_xauusd_h1@v1 | base | XAUUSD | H1 | 10Y | 659 | +10.1 | +0.015 ±0.047 | 1.048 | 22.9 |  |
| stoch_daily_breakout_xauusd_h1@v1 | flip | XAUUSD | H1 | 5Y | 344 | -37.1 | -0.108 ±0.070 | 0.737 | 40.7 |  |
| stoch_daily_breakout_xauusd_h1@v1 | flip | XAUUSD | H1 | 10Y | 659 | -62.1 | -0.094 ±0.049 | 0.756 | 63.1 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_long | XAUUSD | H1 | 5Y | 549 | +36.5 | +0.066 ±0.058 | 1.192 | 13.9 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_long | XAUUSD | H1 | 10Y | 987 | +20.2 | +0.020 ±0.042 | 1.059 | 28.5 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_short | XAUUSD | H1 | 5Y | 547 | -63.5 | -0.116 ±0.058 | 0.736 | 71.2 |  |
| stoch_daily_breakout_xauusd_h1@v1 | anytime_short | XAUUSD | H1 | 10Y | 983 | -88.0 | -0.090 ±0.042 | 0.78 | 99.4 |  |
