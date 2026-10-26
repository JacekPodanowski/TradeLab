# JOB auto-stress-eu_close_selloff_continuation_f-v5 | backtest | eu_close_selloff_continuation_f@v5 | 2026-10-26 20:24 UTC | 4 runs in 12s
Q: Does eu_close_selloff_continuation_f@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | base | 5Y | 140 | +26.7 | +0.191 ±0.164 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | base | 10Y | 237 | +49.1 | +0.207 ±0.129 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | base | NAS100 | M15 | 5Y | 95 | +17.9 | +0.189 ±0.195 | 1.445 | 4.7 | n<100 |
| eu_close_selloff_continuation_f@v5 | base | NAS100 | M15 | 10Y | 159 | +32.4 | +0.204 ±0.155 | 1.469 | 5.6 |  |
| eu_close_selloff_continuation_f@v5 | base | US500 | M15 | 5Y | 45 | +8.8 | +0.195 ±0.305 | 1.424 | 4.2 | n<100 |
| eu_close_selloff_continuation_f@v5 | base | US500 | M15 | 10Y | 78 | +16.7 | +0.214 ±0.232 | 1.466 | 4.2 | n<100 |
