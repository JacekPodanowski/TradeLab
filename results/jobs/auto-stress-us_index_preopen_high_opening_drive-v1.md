# JOB auto-stress-us_index_preopen_high_opening_drive-v1 | backtest | us_index_preopen_high_opening_drive@v1 | 2026-11-12 21:06 UTC | 2 runs in 6s
Q: Does us_index_preopen_high_opening_drive@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | 5Y | 473 | +63.2 | +0.134 ±0.120 | screen ✓ |
| us_index_preopen_high_opening_drive@v1 | base | 10Y | 1032 | +39.1 | +0.038 ±0.066 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 5Y | 473 | +63.2 | +0.134 ±0.120 | 1.213 | 11.3 |  |
| us_index_preopen_high_opening_drive@v1 | base | NAS100 | M15 | 10Y | 1032 | +39.1 | +0.038 ±0.066 | 1.076 | 40.5 |  |
