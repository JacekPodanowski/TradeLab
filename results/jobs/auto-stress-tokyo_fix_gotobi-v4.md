# JOB auto-stress-tokyo_fix_gotobi-v4 | backtest | tokyo_fix_gotobi@v4 | 2026-10-16 01:07 UTC | 6 runs in 25s
Q: Does tokyo_fix_gotobi@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009; EURJPY slippage 0.012; GBPJPY slippage 0.024

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v4 | base | 5Y | 813 | +59.1 | +0.073 ±0.041 | screen ✓ |
| tokyo_fix_gotobi@v4 | base | 10Y | 1629 | +22.2 | +0.014 ±0.027 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v4 | base | USDJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.073 | 1.527 | 5.9 |  |
| tokyo_fix_gotobi@v4 | base | USDJPY | M5 | 10Y | 543 | +33.4 | +0.061 ±0.044 | 1.313 | 8.8 |  |
| tokyo_fix_gotobi@v4 | base | EURJPY | M5 | 5Y | 271 | +26.4 | +0.097 ±0.066 | 1.489 | 4.4 |  |
| tokyo_fix_gotobi@v4 | base | EURJPY | M5 | 10Y | 543 | +14.5 | +0.027 ±0.043 | 1.126 | 16.3 |  |
| tokyo_fix_gotobi@v4 | base | GBPJPY | M5 | 5Y | 271 | +1.6 | +0.006 ±0.074 | 1.021 | 16.2 |  |
| tokyo_fix_gotobi@v4 | base | GBPJPY | M5 | 10Y | 543 | -25.6 | -0.047 ±0.051 | 0.843 | 47.4 |  |
