# JOB auto-placebo-usdjpy_spx_selloff_rebound-v1 | placebo | usdjpy_spx_selloff_rebound@v1 | 2026-10-15 04:07 UTC | 6 runs in 19s
Q: Does usdjpy_spx_selloff_rebound@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | 5Y | 311 | +19.5 | +0.063 ±0.118 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | base | 10Y | 593 | +42.8 | +0.072 ±0.087 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | flip | 5Y | 311 | -31.3 | -0.101 ±0.136 |  |
| usdjpy_spx_selloff_rebound@v1 | flip | 10Y | 593 | -62.1 | -0.105 ±0.090 |  |
| usdjpy_spx_selloff_rebound@v1 | anytime | 5Y | 1038 | +49.6 | +0.048 ±0.068 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | anytime | 10Y | 2074 | -10.7 | -0.005 ±0.046 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | 5Y | 311 | +0.062 | -0.101 | -0.019 | +0.090 | 0.110 | no better than a random direction |
| usdjpy_spx_selloff_rebound@v1 | 10Y | 593 | +0.072 | -0.105 | -0.014 | +0.061 | 0.035 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 (timing) | 5Y | 311 | 1038 | +0.062 | +0.048 | +0.048 | +0.156 | 0.414 | no better than any moment its filters allow |
| usdjpy_spx_selloff_rebound@v1 (timing) | 10Y | 593 | 2074 | +0.072 | -0.005 | -0.004 | +0.070 | 0.047 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 5Y | 311 | +19.5 | +0.063 ±0.118 | 1.124 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 10Y | 593 | +42.8 | +0.072 ±0.087 | 1.147 | 26.1 |  |
| usdjpy_spx_selloff_rebound@v1 | flip | USDJPY | H1 | 5Y | 311 | -31.3 | -0.101 ±0.136 | 0.829 | 37.2 |  |
| usdjpy_spx_selloff_rebound@v1 | flip | USDJPY | H1 | 10Y | 593 | -62.1 | -0.105 ±0.090 | 0.817 | 70.0 |  |
| usdjpy_spx_selloff_rebound@v1 | anytime | USDJPY | H1 | 5Y | 1038 | +49.6 | +0.048 ±0.068 | 1.092 | 31.1 |  |
| usdjpy_spx_selloff_rebound@v1 | anytime | USDJPY | H1 | 10Y | 2074 | -10.7 | -0.005 ±0.046 | 0.99 | 105.3 |  |
