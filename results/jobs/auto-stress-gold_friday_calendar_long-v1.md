# JOB auto-stress-gold_friday_calendar_long-v1 | backtest | gold_friday_calendar_long@v1 | 2026-10-13 11:42 UTC | 2 runs in 5s
Q: Does gold_friday_calendar_long@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | 5Y | 254 | +13.4 | +0.053 ±0.074 | screen ✓ |
| gold_friday_calendar_long@v1 | base | 10Y | 507 | +24.0 | +0.047 ±0.051 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 5Y | 254 | +13.4 | +0.053 ±0.074 | 1.211 | 8.0 |  |
| gold_friday_calendar_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +24.0 | +0.047 ±0.051 | 1.2 | 8.2 |  |
