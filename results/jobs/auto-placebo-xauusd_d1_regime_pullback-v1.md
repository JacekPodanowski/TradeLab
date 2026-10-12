# JOB auto-placebo-xauusd_d1_regime_pullback-v1 | placebo | xauusd_d1_regime_pullback@v1 | 2026-10-12 00:16 UTC | 6 runs in 26s
Q: Does xauusd_d1_regime_pullback@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | base | 5Y | 242 | +9.8 | +0.041 ±0.035 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | base | 10Y | 526 | +3.7 | +0.007 ±0.017 |  |
| xauusd_d1_regime_pullback@v1 | flip | 5Y | 246 | -10.1 | -0.041 ±0.023 |  |
| xauusd_d1_regime_pullback@v1 | flip | 10Y | 530 | -10.7 | -0.020 ±0.012 |  |
| xauusd_d1_regime_pullback@v1 | anytime | 5Y | 638 | +18.0 | +0.028 ±0.019 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | anytime | 10Y | 1327 | +12.3 | +0.009 ±0.012 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | 5Y | 242 (0 + 4 unpaired) | +0.041 | -0.035 | +0.003 | +0.029 | 0.008 | beats the placebo |
| xauusd_d1_regime_pullback@v1 | 10Y | 526 (0 + 4 unpaired) | +0.007 | -0.017 | -0.005 | +0.009 | 0.084 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 (timing) | 5Y | 242 | 638 | +0.041 | +0.028 | +0.028 | +0.054 | 0.213 | no better than any moment its filters allow |
| xauusd_d1_regime_pullback@v1 (timing) | 10Y | 526 | 1327 | +0.007 | +0.009 | +0.009 | +0.025 | 0.600 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | base | XAUUSD | H4 | 5Y | 242 | +9.8 | +0.041 ±0.035 | 2.35 | 1.3 |  |
| xauusd_d1_regime_pullback@v1 | base | XAUUSD | H4 | 10Y | 526 | +3.7 | +0.007 ±0.017 | 1.207 | 7.1 |  |
| xauusd_d1_regime_pullback@v1 | flip | XAUUSD | H4 | 5Y | 246 | -10.1 | -0.041 ±0.023 | 0.384 | 11.0 |  |
| xauusd_d1_regime_pullback@v1 | flip | XAUUSD | H4 | 10Y | 530 | -10.7 | -0.020 ±0.012 | 0.562 | 11.6 |  |
| xauusd_d1_regime_pullback@v1 | anytime | XAUUSD | H4 | 5Y | 638 | +18.0 | +0.028 ±0.019 | 1.692 | 2.7 |  |
| xauusd_d1_regime_pullback@v1 | anytime | XAUUSD | H4 | 10Y | 1327 | +12.3 | +0.009 ±0.012 | 1.197 | 9.4 |  |
