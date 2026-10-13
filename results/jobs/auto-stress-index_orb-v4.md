# JOB auto-stress-index_orb-v4 | backtest | index_orb@v4 | 2026-10-13 00:33 UTC | 2 runs in 18s
Q: Does index_orb@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v4 | base | 5Y | 860 | +78.3 | +0.091 ±0.117 | screen ✓ |
| index_orb@v4 | base | 10Y | 1676 | +87.6 | +0.052 ±0.085 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v4 | base | NAS100 | M5 | 5Y | 860 | +78.3 | +0.091 ±0.117 | 1.128 | 42.9 |  |
| index_orb@v4 | base | NAS100 | M5 | 10Y | 1676 | +87.6 | +0.052 ±0.085 | 1.071 | 90.9 |  |
