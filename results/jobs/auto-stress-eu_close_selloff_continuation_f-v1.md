# JOB auto-stress-eu_close_selloff_continuation_f-v1 | backtest | eu_close_selloff_continuation_f@v1 | 2026-10-26 20:18 UTC | 4 runs in 33s
Q: Does eu_close_selloff_continuation_f@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | base | 5Y | 183 | +18.5 | +0.101 ±0.144 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | base | 10Y | 313 | +52.3 | +0.167 ±0.112 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 5Y | 128 | +12.9 | +0.101 ±0.169 | 1.217 | 7.6 |  |
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 10Y | 211 | +34.6 | +0.164 ±0.135 | 1.364 | 7.8 |  |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 5Y | 55 | +5.6 | +0.102 ±0.275 | 1.203 | 7.7 | n<100 |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 10Y | 102 | +17.7 | +0.173 ±0.203 | 1.364 | 7.7 |  |
