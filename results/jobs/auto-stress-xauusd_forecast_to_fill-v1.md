# JOB auto-stress-xauusd_forecast_to_fill-v1 | backtest | xauusd_forecast_to_fill@v1 | 2026-10-23 00:34 UTC | 2 runs in 11s
Q: Does xauusd_forecast_to_fill@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | base | 5Y | 454 | +33.8 | +0.075 ±0.088 | screen ✓ |
| xauusd_forecast_to_fill@v1 | base | 10Y | 835 | +17.8 | +0.021 ±0.066 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | base | XAUUSD | H4 | 5Y | 454 | +33.8 | +0.075 ±0.088 | 1.206 | 21.7 |  |
| xauusd_forecast_to_fill@v1 | base | XAUUSD | H4 | 10Y | 835 | +17.8 | +0.021 ±0.066 | 1.055 | 41.3 |  |
