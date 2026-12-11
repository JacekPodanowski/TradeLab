# JOB auto-stress-first_hour_range_continuation-v1 | backtest | first_hour_range_continuation@v1 | 2026-11-04 02:54 UTC | 4 runs in 30s
Q: Does first_hour_range_continuation@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): US500 slippage 0.9; NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| first_hour_range_continuation@v1 | base | 5Y | 37 | +12.5 | +0.338 ±0.511 | n<100 screen ✓ |
| first_hour_range_continuation@v1 | base | 10Y | 100 | +46.1 | +0.461 ±0.410 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| first_hour_range_continuation@v1 | base | US500 | M5 | 5Y | 18 | +3.3 | +0.182 ±0.633 | 1.353 | 3.4 | n<100 |
| first_hour_range_continuation@v1 | base | US500 | M5 | 10Y | 43 | +18.2 | +0.423 ±0.615 | 1.647 | 8.0 | n<100 |
| first_hour_range_continuation@v1 | base | NAS100 | M5 | 5Y | 19 | +9.2 | +0.486 ±0.807 | 1.901 | 4.2 | n<100 |
| first_hour_range_continuation@v1 | base | NAS100 | M5 | 10Y | 57 | +27.9 | +0.490 ±0.553 | 1.712 | 9.4 | n<100 |
