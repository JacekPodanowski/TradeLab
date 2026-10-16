# JOB auto-placebo-golden_master-v10 | placebo | golden_master@v10 | 2026-10-16 00:43 UTC | 6 runs in 66s
Q: Does golden_master@v10's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | screen ✓ |
| golden_master@v10 | flip | 5Y | 149 | -32.6 | -0.219 ±0.192 |  |
| golden_master@v10 | flip | 10Y | 255 | -51.3 | -0.201 ±0.154 |  |
| golden_master@v10 | anytime | 5Y | 2393 | -344.2 | -0.144 ±0.058 |  |
| golden_master@v10 | anytime | 10Y | 4262 | -767.8 | -0.180 ±0.043 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | 5Y | 143 (40 + 6 unpaired) | +0.291 | -0.185 | +0.051 | +0.260 | 0.027 | beats the placebo |
| golden_master@v10 | 10Y | 245 (66 + 10 unpaired) | +0.132 | -0.167 | -0.020 | +0.125 | 0.043 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 (timing) | 5Y | 183 | 2393 | +0.362 | -0.144 | -0.150 | +0.055 | 0.001 | beats any moment |
| golden_master@v10 (timing) | 10Y | 311 | 4262 | +0.178 | -0.180 | -0.179 | -0.025 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | flip | XAUUSD | H1 | 5Y | 149 | -32.6 | -0.219 ±0.192 | 0.672 | 38.2 |  |
| golden_master@v10 | flip | XAUUSD | H1 | 10Y | 255 | -51.3 | -0.201 ±0.154 | 0.707 | 55.6 |  |
| golden_master@v10 | anytime | XAUUSD | H1 | 5Y | 2393 | -344.2 | -0.144 ±0.058 | 0.813 | 397.5 |  |
| golden_master@v10 | anytime | XAUUSD | H1 | 10Y | 4262 | -767.8 | -0.180 ±0.043 | 0.771 | 818.9 |  |
