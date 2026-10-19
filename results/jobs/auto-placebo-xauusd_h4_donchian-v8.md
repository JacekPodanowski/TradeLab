# JOB auto-placebo-xauusd_h4_donchian-v8 | placebo | xauusd_h4_donchian@v8 | 2026-10-19 07:32 UTC | 6 runs in 93s
Q: Does xauusd_h4_donchian@v8's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | base | 5Y | 117 | +59.1 | +0.506 ±0.182 | screen ✓ |
| xauusd_h4_donchian@v8 | base | 10Y | 189 | +64.7 | +0.342 ±0.146 | screen ✓ |
| xauusd_h4_donchian@v8 | flip | 5Y | 142 | -61.5 | -0.433 ±0.146 |  |
| xauusd_h4_donchian@v8 | flip | 10Y | 219 | -70.0 | -0.320 ±0.124 |  |
| xauusd_h4_donchian@v8 | anytime | 5Y | 261 | +31.9 | +0.122 ±0.125 | screen ✓ |
| xauusd_h4_donchian@v8 | anytime | 10Y | 394 | +38.2 | +0.097 ±0.101 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | 5Y | 98 (19 + 44 unpaired) | +0.503 | -0.532 | -0.010 | +0.172 | 0.001 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v8 | 10Y | 160 (29 + 59 unpaired) | +0.322 | -0.331 | -0.003 | +0.145 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 (timing) | 5Y | 117 | 261 | +0.505 | +0.122 | +0.122 | +0.256 | 0.001 | beats any moment |
| xauusd_h4_donchian@v8 (timing) | 10Y | 189 | 394 | +0.342 | +0.097 | +0.095 | +0.207 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 5Y | 117 | +59.1 | +0.506 ±0.182 | 2.303 | 4.4 |  |
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 10Y | 189 | +64.7 | +0.342 ±0.146 | 1.756 | 9.3 |  |
| xauusd_h4_donchian@v8 | flip | XAUUSD | H4 | 5Y | 142 | -61.5 | -0.433 ±0.146 | 0.442 | 63.0 |  |
| xauusd_h4_donchian@v8 | flip | XAUUSD | H4 | 10Y | 219 | -70.0 | -0.320 ±0.124 | 0.562 | 71.5 |  |
| xauusd_h4_donchian@v8 | anytime | XAUUSD | H4 | 5Y | 261 | +31.9 | +0.122 ±0.125 | 1.224 | 14.0 |  |
| xauusd_h4_donchian@v8 | anytime | XAUUSD | H4 | 10Y | 394 | +38.2 | +0.097 ±0.101 | 1.176 | 26.8 |  |
