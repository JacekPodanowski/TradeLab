# JOB auto-stress-golden_master-v4 | backtest | golden_master@v4 | 2026-10-11 21:49 UTC | 2 runs in 10s
Q: Does golden_master@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v4 | base | 5Y | 231 | +43.3 | +0.187 ±0.176 | screen ✓ |
| golden_master@v4 | base | 10Y | 436 | +5.1 | +0.012 ±0.123 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v4 | base | XAUUSD | H1 | 5Y | 231 | +43.3 | +0.187 ±0.176 | 1.308 | 12.6 |  |
| golden_master@v4 | base | XAUUSD | H1 | 10Y | 436 | +5.1 | +0.012 ±0.123 | 1.017 | 58.7 |  |
