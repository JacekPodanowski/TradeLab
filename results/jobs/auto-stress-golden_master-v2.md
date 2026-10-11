# JOB auto-stress-golden_master-v2 | backtest | golden_master@v2 | 2026-10-11 17:26 UTC | 2 runs in 30s
Q: Does golden_master@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v2 | base | 5Y | 195 | +43.0 | +0.221 ±0.199 | screen ✓ |
| golden_master@v2 | base | 10Y | 369 | +21.7 | +0.059 ±0.140 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v2 | base | XAUUSD | H1 | 5Y | 195 | +43.0 | +0.221 ±0.199 | 1.344 | 12.3 |  |
| golden_master@v2 | base | XAUUSD | H1 | 10Y | 369 | +21.7 | +0.059 ±0.140 | 1.084 | 39.1 |  |
