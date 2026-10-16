# JOB auto-placebo-xauusd_h4_breakout_ema-v2 | placebo | xauusd_h4_breakout_ema@v2 | 2026-10-16 00:58 UTC | 6 runs in 47s
Q: Does xauusd_h4_breakout_ema@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | base | 5Y | 142 | +46.6 | +0.328 ±0.195 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | base | 10Y | 241 | +40.9 | +0.170 ±0.147 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | flip | 5Y | 199 | -63.6 | -0.320 ±0.142 |  |
| xauusd_h4_breakout_ema@v2 | flip | 10Y | 319 | -74.0 | -0.232 ±0.115 |  |
| xauusd_h4_breakout_ema@v2 | anytime | 5Y | 277 | +36.6 | +0.132 ±0.136 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | anytime | 10Y | 442 | +39.4 | +0.089 ±0.106 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | 5Y | 109 (33 + 90 unpaired) | +0.272 | -0.291 | -0.008 | +0.184 | 0.011 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_h4_breakout_ema@v2 | 10Y | 179 (62 + 140 unpaired) | +0.137 | -0.220 | -0.046 | +0.099 | 0.018 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 (timing) | 5Y | 142 | 277 | +0.328 | +0.132 | +0.135 | +0.270 | 0.009 | beats any moment |
| xauusd_h4_breakout_ema@v2 (timing) | 10Y | 241 | 442 | +0.170 | +0.089 | +0.089 | +0.189 | 0.082 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 5Y | 142 | +46.6 | +0.328 ±0.195 | 1.636 | 9.2 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 10Y | 241 | +40.9 | +0.170 ±0.147 | 1.296 | 11.5 |  |
| xauusd_h4_breakout_ema@v2 | flip | XAUUSD | H4 | 5Y | 199 | -63.6 | -0.320 ±0.142 | 0.574 | 73.3 |  |
| xauusd_h4_breakout_ema@v2 | flip | XAUUSD | H4 | 10Y | 319 | -74.0 | -0.232 ±0.115 | 0.672 | 83.8 |  |
| xauusd_h4_breakout_ema@v2 | anytime | XAUUSD | H4 | 5Y | 277 | +36.6 | +0.132 ±0.136 | 1.227 | 13.4 |  |
| xauusd_h4_breakout_ema@v2 | anytime | XAUUSD | H4 | 10Y | 442 | +39.4 | +0.089 ±0.106 | 1.15 | 22.5 |  |
