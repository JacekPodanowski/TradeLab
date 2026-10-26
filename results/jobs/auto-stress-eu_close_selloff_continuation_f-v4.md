# JOB auto-stress-eu_close_selloff_continuation_f-v4 | backtest | eu_close_selloff_continuation_f@v4 | 2026-10-26 07:56 UTC | 4 runs in 12s
Q: Does eu_close_selloff_continuation_f@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | base | 5Y | 329 | +11.0 | +0.033 ±0.100 |  |
| eu_close_selloff_continuation_f@v4 | base | 10Y | 575 | +59.8 | +0.104 ±0.078 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | base | NAS100 | M15 | 5Y | 235 | +4.3 | +0.018 ±0.116 | 1.039 | 10.7 |  |
| eu_close_selloff_continuation_f@v4 | base | NAS100 | M15 | 10Y | 400 | +34.2 | +0.086 ±0.092 | 1.188 | 10.7 |  |
| eu_close_selloff_continuation_f@v4 | base | US500 | M15 | 5Y | 94 | +6.7 | +0.071 ±0.192 | 1.153 | 8.7 | n<100 |
| eu_close_selloff_continuation_f@v4 | base | US500 | M15 | 10Y | 175 | +25.6 | +0.146 ±0.144 | 1.327 | 8.7 |  |
