# JOB auto-placebo-xauusd_h4_donchian-v3 | placebo | xauusd_h4_donchian@v3 | 2026-10-26 19:28 UTC | 6 runs in 25s
Q: Does xauusd_h4_donchian@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v3 | base | 5Y | 118 | +23.7 | +0.201 ±0.290 | screen ✓ |
| xauusd_h4_donchian@v3 | base | 10Y | 224 | +33.6 | +0.150 ±0.220 | screen ✓ |
| xauusd_h4_donchian@v3 | flip | 5Y | 213 | -43.7 | -0.205 ±0.129 |  |
| xauusd_h4_donchian@v3 | flip | 10Y | 383 | -69.9 | -0.182 ±0.096 |  |
| xauusd_h4_donchian@v3 | anytime | 5Y | 295 | +37.3 | +0.126 ±0.159 | screen ✓ |
| xauusd_h4_donchian@v3 | anytime | 10Y | 560 | +31.2 | +0.056 ±0.112 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v3 | 5Y | 109 (9 + 104 unpaired) | +0.223 | -0.241 | -0.013 | +0.200 | 0.034 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v3 | 10Y | 206 (18 + 177 unpaired) | +0.183 | -0.190 | -0.000 | +0.146 | 0.024 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v3 (timing) | 5Y | 118 | 295 | +0.201 | +0.126 | +0.124 | +0.311 | 0.260 | no better than any moment its filters allow |
| xauusd_h4_donchian@v3 (timing) | 10Y | 224 | 560 | +0.150 | +0.056 | +0.059 | +0.199 | 0.134 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v3 | base | XAUUSD | H4 | 5Y | 118 | +23.7 | +0.201 ±0.290 | 1.373 | 20.1 |  |
| xauusd_h4_donchian@v3 | base | XAUUSD | H4 | 10Y | 224 | +33.6 | +0.150 ±0.220 | 1.269 | 25.3 |  |
| xauusd_h4_donchian@v3 | flip | XAUUSD | H4 | 5Y | 213 | -43.7 | -0.205 ±0.129 | 0.682 | 48.1 |  |
| xauusd_h4_donchian@v3 | flip | XAUUSD | H4 | 10Y | 383 | -69.9 | -0.182 ±0.096 | 0.712 | 70.7 |  |
| xauusd_h4_donchian@v3 | anytime | XAUUSD | H4 | 5Y | 295 | +37.3 | +0.126 ±0.159 | 1.269 | 18.1 |  |
| xauusd_h4_donchian@v3 | anytime | XAUUSD | H4 | 10Y | 560 | +31.2 | +0.056 ±0.112 | 1.114 | 29.6 |  |
