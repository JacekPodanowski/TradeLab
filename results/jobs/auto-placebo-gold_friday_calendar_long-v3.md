# JOB auto-placebo-gold_friday_calendar_long-v3 | placebo | gold_friday_calendar_long@v3 | 2026-10-28 09:37 UTC | 6 runs in 16s
Q: Does gold_friday_calendar_long@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | 5Y | 184 | +20.1 | +0.109 ±0.093 | screen ✓ |
| gold_friday_calendar_long@v3 | base | 10Y | 358 | +31.0 | +0.087 ±0.062 | screen ✓ |
| gold_friday_calendar_long@v3 | flip | 5Y | 184 | -21.7 | -0.118 ±0.089 |  |
| gold_friday_calendar_long@v3 | flip | 10Y | 358 | -44.4 | -0.124 ±0.059 |  |
| gold_friday_calendar_long@v3 | anytime | 5Y | 184 | +20.1 | +0.109 ±0.093 | screen ✓ |
| gold_friday_calendar_long@v3 | anytime | 10Y | 358 | +31.0 | +0.087 ±0.062 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | 5Y | 184 | +0.109 | -0.118 | -0.002 | +0.085 | 0.018 | beats the placebo |
| gold_friday_calendar_long@v3 | 10Y | 358 | +0.087 | -0.124 | -0.020 | +0.037 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 (timing) | 5Y | 184 | 184 | +0.109 | +0.109 | +0.109 | +0.109 | 1.000 | not measurable: the anytime twin took the same trades (the entry is its time window) |
| gold_friday_calendar_long@v3 (timing) | 10Y | 358 | 358 | +0.087 | +0.087 | +0.087 | +0.087 | 1.000 | not measurable: the anytime twin took the same trades (the entry is its time window) |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 5Y | 184 | +20.1 | +0.109 ±0.093 | 1.456 | 6.2 |  |
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 10Y | 358 | +31.0 | +0.087 ±0.062 | 1.379 | 6.5 |  |
| gold_friday_calendar_long@v3 | flip | XAUUSD | H1 | 5Y | 184 | -21.7 | -0.118 ±0.089 | 0.67 | 23.6 |  |
| gold_friday_calendar_long@v3 | flip | XAUUSD | H1 | 10Y | 358 | -44.4 | -0.124 ±0.059 | 0.63 | 44.4 |  |
| gold_friday_calendar_long@v3 | anytime | XAUUSD | H1 | 5Y | 184 | +20.1 | +0.109 ±0.093 | 1.456 | 6.2 |  |
| gold_friday_calendar_long@v3 | anytime | XAUUSD | H1 | 10Y | 358 | +31.0 | +0.087 ±0.062 | 1.379 | 6.5 |  |
