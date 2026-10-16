# JOB auto-stress-xauusd_h4_donchian-v6 | backtest | xauusd_h4_donchian@v6 | 2026-10-16 01:08 UTC | 2 runs in 10s
Q: Does xauusd_h4_donchian@v6 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | 5Y | 131 | +50.9 | +0.389 ±0.210 | screen ✓ |
| xauusd_h4_donchian@v6 | base | 10Y | 215 | +39.1 | +0.182 ±0.162 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 5Y | 131 | +50.9 | +0.389 ±0.210 | 1.74 | 10.3 |  |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 10Y | 215 | +39.1 | +0.182 ±0.162 | 1.301 | 16.3 |  |
