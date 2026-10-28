# JOB auto-stress-gold_friday_calendar_long-v2 | backtest | gold_friday_calendar_long@v2 | 2026-10-27 23:54 UTC | 2 runs in 9s
Q: Does gold_friday_calendar_long@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | 5Y | 138 | +11.0 | +0.080 ±0.105 | screen ✓ |
| gold_friday_calendar_long@v2 | base | 10Y | 234 | +11.7 | +0.050 ±0.074 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 5Y | 138 | +11.0 | +0.080 ±0.105 | 1.319 | 5.3 |  |
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 10Y | 234 | +11.7 | +0.050 ±0.074 | 1.212 | 5.3 |  |
