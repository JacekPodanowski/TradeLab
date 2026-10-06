# JOB orb30-break-stress | backtest | nas100_orb30_break@v1 | 2026-10-06 07:40 UTC | 2 runs in 200s
Q: Does nas100_orb30_break keep its result under 3 points of NAS100 slippage a fill instead of 0.5?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| nas100_orb30_break@v1 | base | 5Y | 1155 | -12.1 | -0.010 ±0.059 |  |
| nas100_orb30_break@v1 | base | 10Y | 2276 | -346.2 | -0.152 ±0.041 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| nas100_orb30_break@v1 | base | NAS100 | M5 | 5Y | 1155 | -12.1 | -0.010 ±0.059 | 0.982 | 36.7 |  |
| nas100_orb30_break@v1 | base | NAS100 | M5 | 10Y | 2276 | -346.2 | -0.152 ±0.041 | 0.76 | 352.3 |  |
