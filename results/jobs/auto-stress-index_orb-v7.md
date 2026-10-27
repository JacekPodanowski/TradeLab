# JOB auto-stress-index_orb-v7 | backtest | index_orb@v7 | 2026-10-27 13:45 UTC | 2 runs in 28s
Q: Does index_orb@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v7 | base | 5Y | 261 | +141.1 | +0.541 ±0.247 | screen ✓ |
| index_orb@v7 | base | 10Y | 464 | +172.6 | +0.372 ±0.184 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v7 | base | NAS100 | M5 | 5Y | 261 | +141.1 | +0.541 ±0.247 | 1.84 | 25.3 |  |
| index_orb@v7 | base | NAS100 | M5 | 10Y | 464 | +172.6 | +0.372 ±0.184 | 1.542 | 25.3 |  |
