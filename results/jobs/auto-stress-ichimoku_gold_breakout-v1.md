# JOB auto-stress-ichimoku_gold_breakout-v1 | backtest | ichimoku_gold_breakout@v1 | 2026-10-13 00:22 UTC | 2 runs in 7s
Q: Does ichimoku_gold_breakout@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | base | 5Y | 547 | +16.1 | +0.030 ±0.095 |  |
| ichimoku_gold_breakout@v1 | base | 10Y | 1050 | +1.0 | +0.001 ±0.068 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | base | XAUUSD | H1 | 5Y | 547 | +16.1 | +0.030 ±0.095 | 1.047 | 63.7 |  |
| ichimoku_gold_breakout@v1 | base | XAUUSD | H1 | 10Y | 1050 | +1.0 | +0.001 ±0.068 | 1.002 | 80.4 |  |
