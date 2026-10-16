# JOB auto-stress-tokyo_fix_gotobi-v5 | backtest | tokyo_fix_gotobi@v5 | 2026-10-16 06:49 UTC | 6 runs in 24s
Q: Does tokyo_fix_gotobi@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009; EURJPY slippage 0.012; GBPJPY slippage 0.024

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | 5Y | 813 | +66.4 | +0.082 ±0.024 | screen ✓ |
| tokyo_fix_gotobi@v5 | base | 10Y | 1629 | +40.5 | +0.025 ±0.015 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 5Y | 271 | +31.5 | +0.116 ±0.041 | 2.133 | 2.9 |  |
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 10Y | 543 | +29.6 | +0.055 ±0.025 | 1.534 | 6.5 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 5Y | 271 | +23.5 | +0.087 ±0.038 | 1.888 | 2.9 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 10Y | 543 | +16.1 | +0.030 ±0.024 | 1.269 | 9.9 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 5Y | 271 | +11.4 | +0.042 ±0.044 | 1.299 | 4.7 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 10Y | 543 | -5.2 | -0.010 ±0.029 | 0.938 | 21.6 |  |
