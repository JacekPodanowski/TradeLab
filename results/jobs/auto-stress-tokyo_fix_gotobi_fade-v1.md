# JOB auto-stress-tokyo_fix_gotobi_fade-v1 | backtest | tokyo_fix_gotobi_fade@v1 | 2026-10-28 14:52 UTC | 8 runs in 68s
Q: Does tokyo_fix_gotobi_fade@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009; EURJPY slippage 0.012

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | 5Y | 1164 | +151.3 | +0.130 ±0.030 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | base | 10Y | 2340 | +128.0 | +0.055 ±0.019 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 5Y | 291 | +43.3 | +0.149 ±0.065 | 1.825 | 4.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 10Y | 585 | +44.4 | +0.076 ±0.039 | 1.447 | 8.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 5Y | 291 | +43.3 | +0.149 ±0.065 | 1.825 | 4.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 10Y | 585 | +44.4 | +0.076 ±0.039 | 1.447 | 8.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 5Y | 291 | +32.4 | +0.111 ±0.057 | 1.677 | 4.4 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 10Y | 585 | +19.6 | +0.034 ±0.037 | 1.184 | 14.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 5Y | 291 | +32.4 | +0.111 ±0.057 | 1.677 | 4.4 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 10Y | 585 | +19.6 | +0.034 ±0.037 | 1.184 | 14.3 |  |
