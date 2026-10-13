# JOB auto-stress-tokyo_fix_gotobi-v1 | backtest | tokyo_fix_gotobi@v1 | 2026-10-13 12:37 UTC | 6 runs in 24s
Q: Does tokyo_fix_gotobi@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009; EURJPY slippage 0.012; GBPJPY slippage 0.024

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | 5Y | 813 | +91.2 | +0.112 ±0.036 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 10Y | 1629 | +42.5 | +0.026 ±0.023 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 5Y | 271 | +44.0 | +0.162 ±0.063 | 1.99 | 3.9 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 10Y | 543 | +38.7 | +0.071 ±0.038 | 1.441 | 9.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 5Y | 271 | +33.8 | +0.125 ±0.056 | 1.835 | 3.8 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 10Y | 543 | +19.1 | +0.035 ±0.036 | 1.205 | 16.3 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 5Y | 271 | +13.4 | +0.050 ±0.065 | 1.226 | 11.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 10Y | 543 | -15.3 | -0.028 ±0.043 | 0.884 | 37.1 |  |
