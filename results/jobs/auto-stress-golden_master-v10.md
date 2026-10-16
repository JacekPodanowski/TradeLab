# JOB auto-stress-golden_master-v10 | backtest | golden_master@v10 | 2026-10-16 00:44 UTC | 2 runs in 20s
Q: Does golden_master@v10 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 183 | +56.6 | +0.309 ±0.227 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +35.0 | +0.113 ±0.167 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +56.6 | +0.309 ±0.227 | 1.525 | 8.5 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +35.0 | +0.113 ±0.167 | 1.173 | 44.3 |  |
