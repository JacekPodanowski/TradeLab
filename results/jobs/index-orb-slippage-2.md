# JOB index-orb-slippage-2 | backtest | index_orb@v1 | 2026-10-06 04:28 UTC | 2 runs in 252s
Q: Does index_orb's +0.15R a trade on NAS100 survive 2 points of slippage a fill instead of 0.5?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 2

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base | 5Y | 868 | +62.0 | +0.071 ±0.117 | screen ✓ |
| index_orb@v1 | base | 10Y | 1687 | +32.0 | +0.019 ±0.085 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base | NAS100 | M5 | 5Y | 868 | +62.0 | +0.071 ±0.117 | 1.096 | 40.9 |  |
| index_orb@v1 | base | NAS100 | M5 | 10Y | 1687 | +32.0 | +0.019 ±0.085 | 1.025 | 106.7 |  |
