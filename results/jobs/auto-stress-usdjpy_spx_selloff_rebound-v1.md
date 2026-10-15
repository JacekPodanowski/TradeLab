# JOB auto-stress-usdjpy_spx_selloff_rebound-v1 | backtest | usdjpy_spx_selloff_rebound@v1 | 2026-10-15 04:08 UTC | 2 runs in 5s
Q: Does usdjpy_spx_selloff_rebound@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | 5Y | 311 | +14.2 | +0.046 ±0.117 |  |
| usdjpy_spx_selloff_rebound@v1 | base | 10Y | 593 | +31.2 | +0.053 ±0.086 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 5Y | 311 | +14.2 | +0.046 ±0.117 | 1.089 | 21.6 |  |
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 10Y | 593 | +31.2 | +0.053 ±0.086 | 1.106 | 30.4 |  |
