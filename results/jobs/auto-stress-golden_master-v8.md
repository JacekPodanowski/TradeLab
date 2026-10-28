# JOB auto-stress-golden_master-v8 | backtest | golden_master@v8 | 2026-10-28 07:27 UTC | 2 runs in 9s
Q: Does golden_master@v8 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v8 | base | 5Y | 227 | +70.4 | +0.310 ±0.233 | screen ✓ |
| golden_master@v8 | base | 10Y | 431 | +35.0 | +0.081 ±0.158 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v8 | base | XAUUSD | H1 | 5Y | 227 | +70.4 | +0.310 ±0.233 | 1.501 | 11.9 |  |
| golden_master@v8 | base | XAUUSD | H1 | 10Y | 431 | +35.0 | +0.081 ±0.158 | 1.118 | 54.9 |  |
