# JOB auto-stress-golden_master-v7 | backtest | golden_master@v7 | 2026-10-14 00:37 UTC | 2 runs in 8s
Q: Does golden_master@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v7 | base | 5Y | 230 | +61.6 | +0.268 ±0.204 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +17.4 | +0.040 ±0.138 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +61.6 | +0.268 ±0.204 | 1.436 | 13.0 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +17.4 | +0.040 ±0.138 | 1.059 | 63.2 |  |
