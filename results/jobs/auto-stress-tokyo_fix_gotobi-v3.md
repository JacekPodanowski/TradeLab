# JOB auto-stress-tokyo_fix_gotobi-v3 | backtest | tokyo_fix_gotobi@v3 | 2026-10-15 13:32 UTC | 6 runs in 24s
Q: Does tokyo_fix_gotobi@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009; EURJPY slippage 0.012; GBPJPY slippage 0.024

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v3 | base | 5Y | 873 | +91.9 | +0.105 ±0.034 | screen ✓ |
| tokyo_fix_gotobi@v3 | base | 10Y | 1755 | +45.0 | +0.026 ±0.022 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v3 | base | USDJPY | M5 | 5Y | 291 | +45.4 | +0.156 ±0.061 | 1.941 | 4.8 |  |
| tokyo_fix_gotobi@v3 | base | USDJPY | M5 | 10Y | 585 | +42.1 | +0.072 ±0.036 | 1.448 | 9.6 |  |
| tokyo_fix_gotobi@v3 | base | EURJPY | M5 | 5Y | 291 | +34.1 | +0.117 ±0.055 | 1.761 | 4.2 |  |
| tokyo_fix_gotobi@v3 | base | EURJPY | M5 | 10Y | 585 | +19.3 | +0.033 ±0.035 | 1.19 | 16.4 |  |
| tokyo_fix_gotobi@v3 | base | GBPJPY | M5 | 5Y | 291 | +12.4 | +0.043 ±0.063 | 1.191 | 12.6 |  |
| tokyo_fix_gotobi@v3 | base | GBPJPY | M5 | 10Y | 585 | -16.3 | -0.028 ±0.042 | 0.886 | 40.3 |  |
