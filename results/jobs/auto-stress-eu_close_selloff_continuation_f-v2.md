# JOB auto-stress-eu_close_selloff_continuation_f-v2 | backtest | eu_close_selloff_continuation_f@v2 | 2026-10-25 07:36 UTC | 4 runs in 12s
Q: Does eu_close_selloff_continuation_f@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | base | 5Y | 516 | +4.8 | +0.009 ±0.082 |  |
| eu_close_selloff_continuation_f@v2 | base | 10Y | 881 | +12.1 | +0.014 ±0.065 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | base | NAS100 | M15 | 5Y | 309 | +8.6 | +0.028 ±0.104 | 1.059 | 19.4 |  |
| eu_close_selloff_continuation_f@v2 | base | NAS100 | M15 | 10Y | 527 | +19.7 | +0.037 ±0.083 | 1.076 | 19.4 |  |
| eu_close_selloff_continuation_f@v2 | base | US500 | M15 | 5Y | 207 | -3.8 | -0.018 ±0.135 | 0.966 | 14.4 |  |
| eu_close_selloff_continuation_f@v2 | base | US500 | M15 | 10Y | 354 | -7.7 | -0.022 ±0.106 | 0.961 | 18.3 |  |
