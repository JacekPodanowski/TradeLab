# JOB auto-stress-golden_master-v1 | backtest | golden_master@v1 | 2026-10-10 19:41 UTC | 2 runs in 7s
Q: Does golden_master@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v1 | base | 5Y | 228 | +40.0 | +0.175 ±0.180 | screen ✓ |
| golden_master@v1 | base | 10Y | 429 | +7.7 | +0.018 ±0.127 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v1 | base | XAUUSD | H1 | 5Y | 228 | +40.0 | +0.175 ±0.180 | 1.274 | 12.2 |  |
| golden_master@v1 | base | XAUUSD | H1 | 10Y | 429 | +7.7 | +0.018 ±0.127 | 1.026 | 54.6 |  |
