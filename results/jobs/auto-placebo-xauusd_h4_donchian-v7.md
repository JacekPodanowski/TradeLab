# JOB auto-placebo-xauusd_h4_donchian-v7 | placebo | xauusd_h4_donchian@v7 | 2026-10-26 19:29 UTC | 6 runs in 42s
Q: Does xauusd_h4_donchian@v7's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | base | 5Y | 100 | +52.6 | +0.526 ±0.242 | screen ✓ |
| xauusd_h4_donchian@v7 | base | 10Y | 160 | +49.9 | +0.312 ±0.190 | screen ✓ |
| xauusd_h4_donchian@v7 | flip | 5Y | 135 | -62.5 | -0.463 ±0.162 |  |
| xauusd_h4_donchian@v7 | flip | 10Y | 206 | -76.2 | -0.370 ±0.138 |  |
| xauusd_h4_donchian@v7 | anytime | 5Y | 209 | +39.3 | +0.188 ±0.162 | screen ✓ |
| xauusd_h4_donchian@v7 | anytime | 10Y | 321 | +49.0 | +0.153 ±0.130 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | 5Y | 83 (17 + 52 unpaired) | +0.381 | -0.473 | -0.040 | +0.165 | 0.001 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v7 | 10Y | 129 (31 + 77 unpaired) | +0.234 | -0.402 | -0.088 | +0.082 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 (timing) | 5Y | 100 | 209 | +0.526 | +0.188 | +0.191 | +0.355 | 0.001 | beats any moment |
| xauusd_h4_donchian@v7 (timing) | 10Y | 160 | 321 | +0.312 | +0.153 | +0.157 | +0.284 | 0.024 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | base | XAUUSD | H4 | 5Y | 100 | +52.6 | +0.526 ±0.242 | 2.095 | 5.7 |  |
| xauusd_h4_donchian@v7 | base | XAUUSD | H4 | 10Y | 160 | +49.9 | +0.312 ±0.190 | 1.56 | 12.5 |  |
| xauusd_h4_donchian@v7 | flip | XAUUSD | H4 | 5Y | 135 | -62.5 | -0.463 ±0.162 | 0.433 | 66.3 |  |
| xauusd_h4_donchian@v7 | flip | XAUUSD | H4 | 10Y | 206 | -76.2 | -0.370 ±0.138 | 0.526 | 78.2 |  |
| xauusd_h4_donchian@v7 | anytime | XAUUSD | H4 | 5Y | 209 | +39.3 | +0.188 ±0.162 | 1.32 | 12.0 |  |
| xauusd_h4_donchian@v7 | anytime | XAUUSD | H4 | 10Y | 321 | +49.0 | +0.153 ±0.130 | 1.255 | 23.7 |  |
