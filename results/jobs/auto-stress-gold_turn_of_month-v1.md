# JOB auto-stress-gold_turn_of_month-v1 | backtest | gold_turn_of_month@v1 | 2026-10-28 07:26 UTC | 2 runs in 7s
Q: Does gold_turn_of_month@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_turn_of_month@v1 | base | 5Y | 75 | +14.2 | +0.189 ±0.204 | n<100 screen ✓ |
| gold_turn_of_month@v1 | base | 10Y | 150 | +19.1 | +0.127 ±0.141 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_turn_of_month@v1 | base | XAUUSD | H1 | 5Y | 75 | +14.2 | +0.189 ±0.204 | 1.571 | 4.2 | n<100 |
| gold_turn_of_month@v1 | base | XAUUSD | H1 | 10Y | 150 | +19.1 | +0.127 ±0.141 | 1.352 | 9.1 |  |
