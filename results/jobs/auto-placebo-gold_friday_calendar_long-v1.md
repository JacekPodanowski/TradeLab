# JOB auto-placebo-gold_friday_calendar_long-v1 | placebo | gold_friday_calendar_long@v1 | 2026-10-13 11:42 UTC | 6 runs in 15s
Q: Does gold_friday_calendar_long@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | 5Y | 254 | +15.4 | +0.061 ±0.074 | screen ✓ |
| gold_friday_calendar_long@v1 | base | 10Y | 507 | +29.5 | +0.058 ±0.051 | screen ✓ |
| gold_friday_calendar_long@v1 | flip | 5Y | 254 | -20.7 | -0.082 ±0.074 |  |
| gold_friday_calendar_long@v1 | flip | 10Y | 507 | -46.4 | -0.092 ±0.049 |  |
| gold_friday_calendar_long@v1 | anytime | 5Y | 254 | +15.4 | +0.061 ±0.074 | screen ✓ |
| gold_friday_calendar_long@v1 | anytime | 10Y | 507 | +29.5 | +0.058 ±0.051 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | 5Y | 254 | +0.061 | -0.082 | -0.008 | +0.061 | 0.051 | no better than a random direction |
| gold_friday_calendar_long@v1 | 10Y | 507 | +0.058 | -0.091 | -0.015 | +0.031 | 0.004 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 (timing) | 5Y | 254 | 254 | +0.061 | +0.061 | +0.061 | +0.061 | 1.000 | no better than any moment its filters allow |
| gold_friday_calendar_long@v1 (timing) | 10Y | 507 | 507 | +0.058 | +0.058 | +0.058 | +0.058 | 1.000 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 5Y | 254 | +15.4 | +0.061 ±0.074 | 1.245 | 7.7 |  |
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +29.5 | +0.058 ±0.051 | 1.25 | 7.8 |  |
| gold_friday_calendar_long@v1 | flip | XAUUSD | H1 | 5Y | 254 | -20.7 | -0.082 ±0.074 | 0.752 | 23.3 |  |
| gold_friday_calendar_long@v1 | flip | XAUUSD | H1 | 10Y | 507 | -46.4 | -0.092 ±0.049 | 0.708 | 47.0 |  |
| gold_friday_calendar_long@v1 | anytime | XAUUSD | H1 | 5Y | 254 | +15.4 | +0.061 ±0.074 | 1.245 | 7.7 |  |
| gold_friday_calendar_long@v1 | anytime | XAUUSD | H1 | 10Y | 507 | +29.5 | +0.058 ±0.051 | 1.25 | 7.8 |  |
