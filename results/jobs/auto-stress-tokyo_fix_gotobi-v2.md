# JOB auto-stress-tokyo_fix_gotobi-v2 | backtest | tokyo_fix_gotobi@v2 | 2026-10-15 13:32 UTC | 6 runs in 26s
Q: Does tokyo_fix_gotobi@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009; EURJPY slippage 0.012; GBPJPY slippage 0.024

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v2 | base | 5Y | 1071 | +93.3 | +0.087 ±0.032 | screen ✓ |
| tokyo_fix_gotobi@v2 | base | 10Y | 2139 | +164.9 | +0.077 ±0.091 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v2 | base | USDJPY | M5 | 5Y | 357 | +48.6 | +0.136 ±0.056 | 1.767 | 4.8 |  |
| tokyo_fix_gotobi@v2 | base | USDJPY | M5 | 10Y | 713 | +50.5 | +0.071 ±0.039 | 1.423 | 10.6 |  |
| tokyo_fix_gotobi@v2 | base | EURJPY | M5 | 5Y | 357 | +36.5 | +0.102 ±0.052 | 1.601 | 3.9 |  |
| tokyo_fix_gotobi@v2 | base | EURJPY | M5 | 10Y | 713 | +33.3 | +0.047 ±0.050 | 1.258 | 20.0 |  |
| tokyo_fix_gotobi@v2 | base | GBPJPY | M5 | 5Y | 357 | +8.3 | +0.023 ±0.059 | 1.096 | 11.4 |  |
| tokyo_fix_gotobi@v2 | base | GBPJPY | M5 | 10Y | 713 | +81.0 | +0.114 ±0.264 | 1.448 | 47.5 |  |
