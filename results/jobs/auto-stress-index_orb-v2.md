# JOB auto-stress-index_orb-v2 | backtest | index_orb@v2 | 2026-10-10 19:18 UTC | 2 runs in 0s
Q: Does index_orb@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base | 5Y | 0 | +0.0 | - | n<100 |
| index_orb@v2 | base | 10Y | 0 | +0.0 | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 5Y | - | - | - | - | - | failed: missing |
| index_orb@v2 | base | NAS100 | M5 | 10Y | - | - | - | - | - | failed: missing |
