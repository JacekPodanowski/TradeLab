# JOB auto-stress-ftse_event_day_auction_short-v1 | backtest | ftse_event_day_auction_short@v1 | 2026-11-01 03:06 UTC | 2 runs in 17s
Q: Does ftse_event_day_auction_short@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): UK100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ftse_event_day_auction_short@v1 | base | 5Y | 39 | +1.9 | +0.048 ±0.218 | n<100 |
| ftse_event_day_auction_short@v1 | base | 10Y | 78 | +13.4 | +0.172 ±0.182 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ftse_event_day_auction_short@v1 | base | UK100 | M5 | 5Y | 39 | +1.9 | +0.048 ±0.218 | 1.147 | 3.0 | n<100 |
| ftse_event_day_auction_short@v1 | base | UK100 | M5 | 10Y | 78 | +13.4 | +0.172 ±0.182 | 1.523 | 3.3 | n<100 |
