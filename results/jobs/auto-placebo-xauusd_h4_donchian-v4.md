# JOB auto-placebo-xauusd_h4_donchian-v4 | placebo | xauusd_h4_donchian@v4 | 2026-10-11 17:26 UTC | 6 runs in 64s
Q: Does xauusd_h4_donchian@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v4 | base | 5Y | 156 | +49.5 | +0.318 ±0.192 | screen ✓ |
| xauusd_h4_donchian@v4 | base | 10Y | 291 | +40.7 | +0.140 ±0.138 | screen ✓ |
| xauusd_h4_donchian@v4 | flip | 5Y | 201 | -65.5 | -0.326 ±0.145 |  |
| xauusd_h4_donchian@v4 | flip | 10Y | 359 | -89.0 | -0.248 ±0.112 |  |
| xauusd_h4_donchian@v4 | anytime | 5Y | 307 | +50.9 | +0.166 ±0.134 | screen ✓ |
| xauusd_h4_donchian@v4 | anytime | 10Y | 564 | +45.2 | +0.080 ±0.098 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v4 | 5Y | 128 (28 + 73 unpaired) | +0.248 | -0.340 | -0.040 | +0.130 | 0.005 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_donchian@v4 | 10Y | 234 (57 + 125 unpaired) | +0.137 | -0.303 | -0.087 | +0.035 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v4 (timing) | 5Y | 156 | 307 | +0.318 | +0.166 | +0.168 | +0.296 | 0.030 | beats any moment |
| xauusd_h4_donchian@v4 (timing) | 10Y | 291 | 564 | +0.140 | +0.080 | +0.083 | +0.174 | 0.144 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v4 | base | XAUUSD | H4 | 5Y | 156 | +49.5 | +0.318 ±0.192 | 1.574 | 11.3 |  |
| xauusd_h4_donchian@v4 | base | XAUUSD | H4 | 10Y | 291 | +40.7 | +0.140 ±0.138 | 1.225 | 25.9 |  |
| xauusd_h4_donchian@v4 | flip | XAUUSD | H4 | 5Y | 201 | -65.5 | -0.326 ±0.145 | 0.577 | 69.5 |  |
| xauusd_h4_donchian@v4 | flip | XAUUSD | H4 | 10Y | 359 | -89.0 | -0.248 ±0.112 | 0.666 | 92.0 |  |
| xauusd_h4_donchian@v4 | anytime | XAUUSD | H4 | 5Y | 307 | +50.9 | +0.166 ±0.134 | 1.277 | 16.0 |  |
| xauusd_h4_donchian@v4 | anytime | XAUUSD | H4 | 10Y | 564 | +45.2 | +0.080 ±0.098 | 1.126 | 28.7 |  |
