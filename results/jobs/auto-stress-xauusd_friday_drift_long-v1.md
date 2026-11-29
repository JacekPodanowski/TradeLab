# JOB auto-stress-xauusd_friday_drift_long-v1 | backtest | xauusd_friday_drift_long@v1 | 2026-11-08 04:06 UTC | 2 runs in 5s
Q: Does xauusd_friday_drift_long@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | 5Y | 253 | +40.6 | +0.160 ±0.254 | screen ✓ |
| xauusd_friday_drift_long@v1 | base | 10Y | 507 | +24.6 | +0.049 ±0.171 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 5Y | 253 | +40.6 | +0.160 ±0.254 | 1.211 | 31.1 |  |
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +24.6 | +0.049 ±0.171 | 1.062 | 69.2 |  |
