# JOB auto-stress-golden_master-v5 | backtest | golden_master@v5 | 2026-10-12 12:59 UTC | 2 runs in 9s
Q: Does golden_master@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v5 | base | 5Y | 232 | +29.5 | +0.127 ±0.169 | screen ✓ |
| golden_master@v5 | base | 10Y | 437 | -10.8 | -0.025 ±0.119 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v5 | base | XAUUSD | H1 | 5Y | 232 | +29.5 | +0.127 ±0.169 | 1.209 | 15.9 |  |
| golden_master@v5 | base | XAUUSD | H1 | 10Y | 437 | -10.8 | -0.025 ±0.119 | 0.963 | 62.3 |  |
