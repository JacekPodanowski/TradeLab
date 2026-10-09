# JOB auto-placebo-xauusd_h4_breakout_ema-v1 | placebo | xauusd_h4_breakout_ema@v1 | 2026-10-09 17:22 UTC | 4 runs in 43s
Q: Does xauusd_h4_breakout_ema@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | 5Y | 168 | +45.6 | +0.271 ±0.178 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 10Y | 325 | +32.4 | +0.100 ±0.126 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | flip | 5Y | 229 | -74.3 | -0.324 ±0.133 |  |
| xauusd_h4_breakout_ema@v1 | flip | 10Y | 425 | -94.3 | -0.222 ±0.100 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | 5Y | 126 (42 + 103 unpaired) | +0.248 | -0.374 | -0.066 | +0.101 | 0.004 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_breakout_ema@v1 | 10Y | 238 (87 + 187 unpaired) | +0.140 | -0.350 | -0.103 | +0.012 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 5Y | 168 | +45.6 | +0.271 ±0.178 | 1.507 | 7.9 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 10Y | 325 | +32.4 | +0.100 ±0.126 | 1.165 | 20.1 |  |
| xauusd_h4_breakout_ema@v1 | flip | XAUUSD | H4 | 5Y | 229 | -74.3 | -0.324 ±0.133 | 0.571 | 80.2 |  |
| xauusd_h4_breakout_ema@v1 | flip | XAUUSD | H4 | 10Y | 425 | -94.3 | -0.222 ±0.100 | 0.686 | 100.2 |  |
