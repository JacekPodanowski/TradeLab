# JOB auto-stress-h_turnaround_tuesday-v1 | backtest | h_turnaround_tuesday@v1 | 2026-10-26 20:25 UTC | 4 runs in 8s
Q: Does h_turnaround_tuesday@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | 5Y | 171 | +16.1 | +0.094 ±0.068 | screen ✓ |
| h_turnaround_tuesday@v1 | base | 10Y | 350 | +18.1 | +0.052 ±0.048 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | NAS100 | H4 | 5Y | 85 | +10.6 | +0.124 ±0.096 | 1.801 | 2.6 | n<100 |
| h_turnaround_tuesday@v1 | base | NAS100 | H4 | 10Y | 172 | +14.4 | +0.084 ±0.069 | 1.468 | 3.4 |  |
| h_turnaround_tuesday@v1 | base | US500 | H4 | 5Y | 86 | +5.6 | +0.065 ±0.096 | 1.361 | 2.9 | n<100 |
| h_turnaround_tuesday@v1 | base | US500 | H4 | 10Y | 178 | +3.8 | +0.021 ±0.066 | 1.108 | 7.3 |  |
