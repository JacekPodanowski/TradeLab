# JOB auto-placebo-xauusd_h4_donchian-v2 | placebo | xauusd_h4_donchian@v2 | 2026-10-26 19:25 UTC | 6 runs in 33s
Q: Does xauusd_h4_donchian@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v2 | base | 5Y | 116 | +29.7 | +0.256 ±0.225 | screen ✓ |
| xauusd_h4_donchian@v2 | base | 10Y | 218 | +26.7 | +0.122 ±0.161 | screen ✓ |
| xauusd_h4_donchian@v2 | flip | 5Y | 147 | -40.3 | -0.274 ±0.175 |  |
| xauusd_h4_donchian@v2 | flip | 10Y | 269 | -68.3 | -0.254 ±0.130 |  |
| xauusd_h4_donchian@v2 | anytime | 5Y | 249 | +39.5 | +0.159 ±0.150 | screen ✓ |
| xauusd_h4_donchian@v2 | anytime | 10Y | 460 | +45.3 | +0.098 ±0.108 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v2 | 5Y | 96 (20 + 51 unpaired) | +0.191 | -0.321 | -0.062 | +0.140 | 0.017 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v2 | 10Y | 176 (42 + 93 unpaired) | +0.116 | -0.347 | -0.115 | +0.030 | 0.004 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v2 (timing) | 5Y | 116 | 249 | +0.256 | +0.159 | +0.163 | +0.319 | 0.172 | no better than any moment its filters allow |
| xauusd_h4_donchian@v2 (timing) | 10Y | 218 | 460 | +0.122 | +0.098 | +0.098 | +0.212 | 0.357 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v2 | base | XAUUSD | H4 | 5Y | 116 | +29.7 | +0.256 ±0.225 | 1.437 | 12.5 |  |
| xauusd_h4_donchian@v2 | base | XAUUSD | H4 | 10Y | 218 | +26.7 | +0.122 ±0.161 | 1.193 | 15.1 |  |
| xauusd_h4_donchian@v2 | flip | XAUUSD | H4 | 5Y | 147 | -40.3 | -0.274 ±0.175 | 0.637 | 42.3 |  |
| xauusd_h4_donchian@v2 | flip | XAUUSD | H4 | 10Y | 269 | -68.3 | -0.254 ±0.130 | 0.661 | 69.3 |  |
| xauusd_h4_donchian@v2 | anytime | XAUUSD | H4 | 5Y | 249 | +39.5 | +0.159 ±0.150 | 1.26 | 12.4 |  |
| xauusd_h4_donchian@v2 | anytime | XAUUSD | H4 | 10Y | 460 | +45.3 | +0.098 ±0.108 | 1.156 | 23.6 |  |
