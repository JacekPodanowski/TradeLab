# JOB auto-stress-index_orb-v3 | backtest | index_orb@v3 | 2026-10-11 17:27 UTC | 2 runs in 44s
Q: Does index_orb@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v3 | base | 5Y | 860 | +82.7 | +0.096 ±0.116 | screen ✓ |
| index_orb@v3 | base | 10Y | 1675 | +93.0 | +0.056 ±0.084 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v3 | base | NAS100 | M5 | 5Y | 860 | +82.7 | +0.096 ±0.116 | 1.132 | 33.1 |  |
| index_orb@v3 | base | NAS100 | M5 | 10Y | 1675 | +93.0 | +0.056 ±0.084 | 1.074 | 87.9 |  |
