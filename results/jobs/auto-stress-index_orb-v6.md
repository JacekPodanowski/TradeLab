# JOB auto-stress-index_orb-v6 | backtest | index_orb@v6 | 2026-10-26 17:25 UTC | 2 runs in 29s
Q: Does index_orb@v6 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v6 | base | 5Y | 400 | +106.5 | +0.266 ±0.179 | screen ✓ |
| index_orb@v6 | base | 10Y | 706 | +171.2 | +0.242 ±0.141 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v6 | base | NAS100 | M5 | 5Y | 400 | +106.5 | +0.266 ±0.179 | 1.388 | 24.8 |  |
| index_orb@v6 | base | NAS100 | M5 | 10Y | 706 | +171.2 | +0.242 ±0.141 | 1.342 | 30.3 |  |
