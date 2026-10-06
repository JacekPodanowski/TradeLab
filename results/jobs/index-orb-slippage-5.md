# JOB index-orb-slippage-5 | backtest | index_orb@v1 | 2026-10-06 04:38 UTC | 2 runs in 226s
Q: Does index_orb's +0.15R a trade on NAS100 survive 5 points of slippage a fill instead of 0.5?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base | 5Y | 868 | -50.0 | -0.058 ±0.110 |  |
| index_orb@v1 | base | 10Y | 1687 | -307.3 | -0.182 ±0.077 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base | NAS100 | M5 | 5Y | 868 | -50.0 | -0.058 ±0.110 | 0.927 | 84.4 |  |
| index_orb@v1 | base | NAS100 | M5 | 10Y | 1687 | -307.3 | -0.182 ±0.077 | 0.785 | 322.2 |  |
