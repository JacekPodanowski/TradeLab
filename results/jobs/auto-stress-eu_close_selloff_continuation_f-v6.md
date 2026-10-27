# JOB auto-stress-eu_close_selloff_continuation_f-v6 | backtest | eu_close_selloff_continuation_f@v6 | 2026-10-27 07:48 UTC | 4 runs in 16s
Q: Does eu_close_selloff_continuation_f@v6 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | 5Y | 258 | +17.5 | +0.068 ±0.112 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | base | 10Y | 438 | +48.8 | +0.111 ±0.088 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 5Y | 180 | +6.5 | +0.036 ±0.132 | 1.078 | 7.6 |  |
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 10Y | 306 | +25.0 | +0.082 ±0.104 | 1.182 | 10.5 |  |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 5Y | 78 | +11.0 | +0.141 ±0.211 | 1.325 | 5.4 | n<100 |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 10Y | 132 | +23.8 | +0.180 ±0.166 | 1.417 | 5.4 |  |
