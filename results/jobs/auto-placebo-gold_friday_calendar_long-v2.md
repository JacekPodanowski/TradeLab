# JOB auto-placebo-gold_friday_calendar_long-v2 | placebo | gold_friday_calendar_long@v2 | 2026-10-27 23:50 UTC | 6 runs in 35s
Q: Does gold_friday_calendar_long@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | 5Y | 138 | +11.9 | +0.086 ±0.105 | screen ✓ |
| gold_friday_calendar_long@v2 | base | 10Y | 234 | +13.6 | +0.058 ±0.074 | screen ✓ |
| gold_friday_calendar_long@v2 | flip | 5Y | 138 | -13.6 | -0.099 ±0.103 |  |
| gold_friday_calendar_long@v2 | flip | 10Y | 234 | -18.8 | -0.080 ±0.073 |  |
| gold_friday_calendar_long@v2 | anytime | 5Y | 138 | +11.9 | +0.086 ±0.105 | screen ✓ |
| gold_friday_calendar_long@v2 | anytime | 10Y | 234 | +13.6 | +0.058 ±0.074 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | 5Y | 138 | +0.086 | -0.099 | -0.007 | +0.094 | 0.060 | no better than a random direction |
| gold_friday_calendar_long@v2 | 10Y | 234 | +0.058 | -0.080 | -0.012 | +0.062 | 0.060 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 (timing) | 5Y | 138 | 138 | +0.086 | +0.086 | +0.086 | +0.086 | 1.000 | not measurable: the anytime twin took the same trades (the entry is its time window) |
| gold_friday_calendar_long@v2 (timing) | 10Y | 234 | 234 | +0.058 | +0.058 | +0.058 | +0.058 | 1.000 | not measurable: the anytime twin took the same trades (the entry is its time window) |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 5Y | 138 | +11.9 | +0.086 ±0.105 | 1.348 | 5.2 |  |
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 10Y | 234 | +13.6 | +0.058 ±0.074 | 1.249 | 5.2 |  |
| gold_friday_calendar_long@v2 | flip | XAUUSD | H1 | 5Y | 138 | -13.6 | -0.099 ±0.103 | 0.718 | 15.5 |  |
| gold_friday_calendar_long@v2 | flip | XAUUSD | H1 | 10Y | 234 | -18.8 | -0.080 ±0.073 | 0.741 | 19.3 |  |
| gold_friday_calendar_long@v2 | anytime | XAUUSD | H1 | 5Y | 138 | +11.9 | +0.086 ±0.105 | 1.348 | 5.2 |  |
| gold_friday_calendar_long@v2 | anytime | XAUUSD | H1 | 10Y | 234 | +13.6 | +0.058 ±0.074 | 1.249 | 5.2 |  |
