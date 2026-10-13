# JOB auto-placebo-ichimoku_gold_breakout-v1 | placebo | ichimoku_gold_breakout@v1 | 2026-10-13 00:22 UTC | 6 runs in 23s
Q: Does ichimoku_gold_breakout@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | base | 5Y | 547 | +31.0 | +0.057 ±0.096 | screen ✓ |
| ichimoku_gold_breakout@v1 | base | 10Y | 1050 | +40.6 | +0.039 ±0.068 | screen ✓ |
| ichimoku_gold_breakout@v1 | flip | 5Y | 549 | -36.1 | -0.066 ±0.094 |  |
| ichimoku_gold_breakout@v1 | flip | 10Y | 1041 | -125.0 | -0.120 ±0.067 |  |
| ichimoku_gold_breakout@v1 | anytime | 5Y | 1400 | +26.4 | +0.019 ±0.058 |  |
| ichimoku_gold_breakout@v1 | anytime | 10Y | 2693 | -24.4 | -0.009 ±0.044 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | 5Y | 471 (76 + 78 unpaired) | +0.072 | -0.046 | +0.012 | +0.105 | 0.141 | no better than a random direction |
| ichimoku_gold_breakout@v1 | 10Y | 897 (153 + 144 unpaired) | +0.057 | -0.119 | -0.031 | +0.037 | 0.015 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 (timing) | 5Y | 547 | 1400 | +0.057 | +0.019 | +0.019 | +0.094 | 0.204 | no better than any moment its filters allow |
| ichimoku_gold_breakout@v1 (timing) | 10Y | 1050 | 2693 | +0.039 | -0.009 | -0.011 | +0.045 | 0.074 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | base | XAUUSD | H1 | 5Y | 547 | +31.0 | +0.057 ±0.096 | 1.093 | 56.3 |  |
| ichimoku_gold_breakout@v1 | base | XAUUSD | H1 | 10Y | 1050 | +40.6 | +0.039 ±0.068 | 1.063 | 56.3 |  |
| ichimoku_gold_breakout@v1 | flip | XAUUSD | H1 | 5Y | 549 | -36.1 | -0.066 ±0.094 | 0.9 | 63.8 |  |
| ichimoku_gold_breakout@v1 | flip | XAUUSD | H1 | 10Y | 1041 | -125.0 | -0.120 ±0.067 | 0.823 | 125.9 |  |
| ichimoku_gold_breakout@v1 | anytime | XAUUSD | H1 | 5Y | 1400 | +26.4 | +0.019 ±0.058 | 1.031 | 79.8 |  |
| ichimoku_gold_breakout@v1 | anytime | XAUUSD | H1 | 10Y | 2693 | -24.4 | -0.009 ±0.044 | 0.985 | 132.7 |  |
