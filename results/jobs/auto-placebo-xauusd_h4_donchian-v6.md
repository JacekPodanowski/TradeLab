# JOB auto-placebo-xauusd_h4_donchian-v6 | placebo | xauusd_h4_donchian@v6 | 2026-10-16 00:59 UTC | 6 runs in 43s
Q: Does xauusd_h4_donchian@v6's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | 5Y | 131 | +52.2 | +0.398 ±0.210 | screen ✓ |
| xauusd_h4_donchian@v6 | base | 10Y | 215 | +41.8 | +0.194 ±0.162 | screen ✓ |
| xauusd_h4_donchian@v6 | flip | 5Y | 173 | -57.2 | -0.331 ±0.155 |  |
| xauusd_h4_donchian@v6 | flip | 10Y | 270 | -65.0 | -0.241 ±0.129 |  |
| xauusd_h4_donchian@v6 | anytime | 5Y | 271 | +41.3 | +0.153 ±0.142 | screen ✓ |
| xauusd_h4_donchian@v6 | anytime | 10Y | 428 | +37.4 | +0.087 ±0.112 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | 5Y | 109 (22 + 64 unpaired) | +0.309 | -0.324 | -0.002 | +0.185 | 0.003 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v6 | 10Y | 176 (39 + 94 unpaired) | +0.158 | -0.260 | -0.046 | +0.100 | 0.009 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 (timing) | 5Y | 131 | 271 | +0.398 | +0.153 | +0.150 | +0.296 | 0.003 | beats any moment |
| xauusd_h4_donchian@v6 (timing) | 10Y | 215 | 428 | +0.194 | +0.087 | +0.087 | +0.200 | 0.062 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 5Y | 131 | +52.2 | +0.398 ±0.210 | 1.764 | 10.0 |  |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 10Y | 215 | +41.8 | +0.194 ±0.162 | 1.324 | 14.4 |  |
| xauusd_h4_donchian@v6 | flip | XAUUSD | H4 | 5Y | 173 | -57.2 | -0.331 ±0.155 | 0.571 | 64.4 |  |
| xauusd_h4_donchian@v6 | flip | XAUUSD | H4 | 10Y | 270 | -65.0 | -0.241 ±0.129 | 0.674 | 71.5 |  |
| xauusd_h4_donchian@v6 | anytime | XAUUSD | H4 | 5Y | 271 | +41.3 | +0.153 ±0.142 | 1.254 | 16.9 |  |
| xauusd_h4_donchian@v6 | anytime | XAUUSD | H4 | 10Y | 428 | +37.4 | +0.087 ±0.112 | 1.139 | 24.2 |  |
