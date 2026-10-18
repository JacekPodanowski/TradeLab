# JOB auto-stress-index_orb-v5 | backtest | index_orb@v5 | 2026-10-18 06:59 UTC | 2 runs in 21s
Q: Does index_orb@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v5 | base | 5Y | 628 | +87.5 | +0.139 ±0.140 | screen ✓ |
| index_orb@v5 | base | 10Y | 1116 | +154.9 | +0.139 ±0.109 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v5 | base | NAS100 | M5 | 5Y | 628 | +87.5 | +0.139 ±0.140 | 1.194 | 25.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 10Y | 1116 | +154.9 | +0.139 ±0.109 | 1.188 | 46.1 |  |
