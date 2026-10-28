# JOB auto-stress-gold_friday_calendar_long-v3 | backtest | gold_friday_calendar_long@v3 | 2026-10-28 09:42 UTC | 2 runs in 6s
Q: Does gold_friday_calendar_long@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | 5Y | 184 | +18.5 | +0.101 ±0.093 | screen ✓ |
| gold_friday_calendar_long@v3 | base | 10Y | 358 | +26.8 | +0.075 ±0.062 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 5Y | 184 | +18.5 | +0.101 ±0.093 | 1.415 | 6.4 |  |
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 10Y | 358 | +26.8 | +0.075 ±0.062 | 1.323 | 7.1 |  |
