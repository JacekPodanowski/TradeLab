# JOB orb30-break-stress | backtest | nas100_orb30_break@v1 | 2026-10-10 19:18 UTC | 2 runs in 0s
Q: Does nas100_orb30_break keep its result under 3 points of NAS100 slippage a fill instead of 0.5?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| nas100_orb30_break@v1 | base | 5Y | 0 | +0.0 | - | n<100 |
| nas100_orb30_break@v1 | base | 10Y | 0 | +0.0 | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| nas100_orb30_break@v1 | base | NAS100 | M5 | 5Y | - | - | - | - | - | failed: missing |
| nas100_orb30_break@v1 | base | NAS100 | M5 | 10Y | - | - | - | - | - | failed: missing |
