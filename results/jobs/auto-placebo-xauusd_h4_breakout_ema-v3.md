# JOB auto-placebo-xauusd_h4_breakout_ema-v3 | placebo | xauusd_h4_breakout_ema@v3 | 2026-10-18 00:47 UTC | 6 runs in 48s
Q: Does xauusd_h4_breakout_ema@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base | 5Y | 111 | +46.2 | +0.417 ±0.224 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | base | 10Y | 178 | +47.5 | +0.267 ±0.173 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | flip | 5Y | 160 | -66.5 | -0.415 ±0.151 |  |
| xauusd_h4_breakout_ema@v3 | flip | 10Y | 246 | -81.6 | -0.332 ±0.125 |  |
| xauusd_h4_breakout_ema@v3 | anytime | 5Y | 219 | +32.5 | +0.148 ±0.154 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | anytime | 10Y | 338 | +46.6 | +0.138 ±0.122 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | 5Y | 83 (28 + 77 unpaired) | +0.409 | -0.507 | -0.050 | +0.158 | 0.001 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_breakout_ema@v3 | 10Y | 132 (46 + 114 unpaired) | +0.275 | -0.451 | -0.086 | +0.075 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 (timing) | 5Y | 111 | 219 | +0.416 | +0.148 | +0.149 | +0.300 | 0.005 | beats any moment |
| xauusd_h4_breakout_ema@v3 (timing) | 10Y | 178 | 338 | +0.267 | +0.138 | +0.136 | +0.257 | 0.038 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base | XAUUSD | H4 | 5Y | 111 | +46.2 | +0.417 ±0.224 | 1.846 | 6.3 |  |
| xauusd_h4_breakout_ema@v3 | base | XAUUSD | H4 | 10Y | 178 | +47.5 | +0.267 ±0.173 | 1.496 | 13.6 |  |
| xauusd_h4_breakout_ema@v3 | flip | XAUUSD | H4 | 5Y | 160 | -66.5 | -0.415 ±0.151 | 0.473 | 76.3 |  |
| xauusd_h4_breakout_ema@v3 | flip | XAUUSD | H4 | 10Y | 246 | -81.6 | -0.332 ±0.125 | 0.554 | 85.6 |  |
| xauusd_h4_breakout_ema@v3 | anytime | XAUUSD | H4 | 5Y | 219 | +32.5 | +0.148 ±0.154 | 1.257 | 13.7 |  |
| xauusd_h4_breakout_ema@v3 | anytime | XAUUSD | H4 | 10Y | 338 | +46.6 | +0.138 ±0.122 | 1.241 | 26.8 |  |
