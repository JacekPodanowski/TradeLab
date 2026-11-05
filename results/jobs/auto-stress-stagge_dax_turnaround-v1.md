# JOB auto-stress-stagge_dax_turnaround-v1 | backtest | stagge_dax_turnaround@v1 | 2026-11-05 00:55 UTC | 2 runs in 16s
Q: Does stagge_dax_turnaround@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| stagge_dax_turnaround@v1 | base | 5Y | 89 | +11.9 | +0.134 ±0.176 | n<100 screen ✓ |
| stagge_dax_turnaround@v1 | base | 10Y | 182 | +21.4 | +0.118 ±0.116 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| stagge_dax_turnaround@v1 | base | GER40 | M5 | 5Y | 89 | +11.9 | +0.134 ±0.176 | 1.348 | 6.0 | n<100 |
| stagge_dax_turnaround@v1 | base | GER40 | M5 | 10Y | 182 | +21.4 | +0.118 ±0.116 | 1.363 | 6.0 |  |
