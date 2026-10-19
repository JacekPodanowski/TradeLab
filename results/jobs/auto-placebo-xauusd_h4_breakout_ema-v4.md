# JOB auto-placebo-xauusd_h4_breakout_ema-v4 | placebo | xauusd_h4_breakout_ema@v4 | 2026-10-19 01:36 UTC | 6 runs in 28s
Q: Does xauusd_h4_breakout_ema@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | 5Y | 134 | +57.6 | +0.430 ±0.170 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | base | 10Y | 212 | +60.1 | +0.283 ±0.136 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | flip | 5Y | 165 | -55.0 | -0.333 ±0.142 |  |
| xauusd_h4_breakout_ema@v4 | flip | 10Y | 258 | -61.7 | -0.239 ±0.117 |  |
| xauusd_h4_breakout_ema@v4 | anytime | 5Y | 267 | +36.8 | +0.138 ±0.121 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | anytime | 10Y | 405 | +45.9 | +0.113 ±0.097 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | 5Y | 95 (39 + 70 unpaired) | +0.528 | -0.510 | +0.008 | +0.200 | 0.001 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_breakout_ema@v4 | 10Y | 157 (55 + 101 unpaired) | +0.283 | -0.319 | -0.019 | +0.128 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 (timing) | 5Y | 134 | 267 | +0.429 | +0.138 | +0.140 | +0.261 | 0.001 | beats any moment |
| xauusd_h4_breakout_ema@v4 (timing) | 10Y | 212 | 405 | +0.283 | +0.113 | +0.112 | +0.206 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 5Y | 134 | +57.6 | +0.430 ±0.170 | 2.059 | 4.1 |  |
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 10Y | 212 | +60.1 | +0.283 ±0.136 | 1.614 | 10.3 |  |
| xauusd_h4_breakout_ema@v4 | flip | XAUUSD | H4 | 5Y | 165 | -55.0 | -0.333 ±0.142 | 0.546 | 60.8 |  |
| xauusd_h4_breakout_ema@v4 | flip | XAUUSD | H4 | 10Y | 258 | -61.7 | -0.239 ±0.117 | 0.653 | 67.9 |  |
| xauusd_h4_breakout_ema@v4 | anytime | XAUUSD | H4 | 5Y | 267 | +36.8 | +0.138 ±0.121 | 1.264 | 13.8 |  |
| xauusd_h4_breakout_ema@v4 | anytime | XAUUSD | H4 | 10Y | 405 | +45.9 | +0.113 ±0.097 | 1.216 | 26.6 |  |
