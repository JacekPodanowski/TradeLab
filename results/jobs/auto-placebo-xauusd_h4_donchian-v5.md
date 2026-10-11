# JOB auto-placebo-xauusd_h4_donchian-v5 | placebo | xauusd_h4_donchian@v5 | 2026-10-11 21:49 UTC | 6 runs in 25s
Q: Does xauusd_h4_donchian@v5's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | base | 5Y | 160 | +43.3 | +0.271 ±0.172 | screen ✓ |
| xauusd_h4_donchian@v5 | base | 10Y | 301 | +45.4 | +0.151 ±0.123 | screen ✓ |
| xauusd_h4_donchian@v5 | flip | 5Y | 217 | -54.6 | -0.252 ±0.134 |  |
| xauusd_h4_donchian@v5 | flip | 10Y | 390 | -72.6 | -0.186 ±0.102 |  |
| xauusd_h4_donchian@v5 | anytime | 5Y | 350 | +47.2 | +0.135 ±0.118 | screen ✓ |
| xauusd_h4_donchian@v5 | anytime | 10Y | 639 | +41.8 | +0.065 ±0.086 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | 5Y | 144 (16 + 73 unpaired) | +0.205 | -0.314 | -0.053 | +0.103 | 0.003 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v5 | 10Y | 264 (37 + 126 unpaired) | +0.127 | -0.269 | -0.069 | +0.044 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 (timing) | 5Y | 160 | 350 | +0.271 | +0.135 | +0.130 | +0.255 | 0.032 | beats any moment |
| xauusd_h4_donchian@v5 (timing) | 10Y | 301 | 639 | +0.151 | +0.066 | +0.065 | +0.153 | 0.056 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | base | XAUUSD | H4 | 5Y | 160 | +43.3 | +0.271 ±0.172 | 1.603 | 13.6 |  |
| xauusd_h4_donchian@v5 | base | XAUUSD | H4 | 10Y | 301 | +45.4 | +0.151 ±0.123 | 1.304 | 20.3 |  |
| xauusd_h4_donchian@v5 | flip | XAUUSD | H4 | 5Y | 217 | -54.6 | -0.252 ±0.134 | 0.623 | 62.1 |  |
| xauusd_h4_donchian@v5 | flip | XAUUSD | H4 | 10Y | 390 | -72.6 | -0.186 ±0.102 | 0.707 | 75.6 |  |
| xauusd_h4_donchian@v5 | anytime | XAUUSD | H4 | 5Y | 350 | +47.2 | +0.135 ±0.118 | 1.251 | 16.2 |  |
| xauusd_h4_donchian@v5 | anytime | XAUUSD | H4 | 10Y | 639 | +41.8 | +0.065 ±0.086 | 1.117 | 27.1 |  |
