# JOB auto-stress-eu_close_selloff_continuation_f-v3 | backtest | eu_close_selloff_continuation_f@v3 | 2026-10-26 20:23 UTC | 4 runs in 14s
Q: Does eu_close_selloff_continuation_f@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v3 | base | 5Y | 192 | +25.7 | +0.134 ±0.141 | screen ✓ |
| eu_close_selloff_continuation_f@v3 | base | 10Y | 334 | +51.8 | +0.155 ±0.108 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v3 | base | NAS100 | M15 | 5Y | 136 | +20.0 | +0.147 ±0.165 | 1.33 | 7.7 |  |
| eu_close_selloff_continuation_f@v3 | base | NAS100 | M15 | 10Y | 227 | +36.0 | +0.158 ±0.129 | 1.352 | 9.9 |  |
| eu_close_selloff_continuation_f@v3 | base | US500 | M15 | 5Y | 56 | +5.7 | +0.103 ±0.270 | 1.208 | 7.7 | n<100 |
| eu_close_selloff_continuation_f@v3 | base | US500 | M15 | 10Y | 107 | +15.8 | +0.148 ±0.195 | 1.312 | 7.7 |  |
