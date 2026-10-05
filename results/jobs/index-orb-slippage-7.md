# JOB index-orb-slippage-7 | backtest | index_orb@v1 | 2026-10-05 16:58 UTC | 2 runs in 181s
Q: Does index_orb's +0.15R a trade on NAS100 survive 7 points of slippage a fill instead of 0.5?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 7

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base | 5Y | 868 | -116.1 | -0.134 ±0.105 |  |
| index_orb@v1 | base | 10Y | 1687 | -486.0 | -0.288 ±0.073 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base | NAS100 | M5 | 5Y | 868 | -116.1 | -0.134 ±0.105 | 0.836 | 137.9 |  |
| index_orb@v1 | base | NAS100 | M5 | 10Y | 1687 | -486.0 | -0.288 ±0.073 | 0.675 | 498.6 |  |
