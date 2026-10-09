# JOB auto-stress-xauusd_h4_donchian-v1 | backtest | xauusd_h4_donchian@v1 | 2026-10-09 16:16 UTC | 2 runs in 15s
Q: Does xauusd_h4_donchian@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | base | 5Y | 156 | +47.1 | +0.302 ±0.191 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 10Y | 291 | +34.5 | +0.118 ±0.137 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 5Y | 156 | +47.1 | +0.302 ±0.191 | 1.542 | 11.4 |  |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 10Y | 291 | +34.5 | +0.118 ±0.137 | 1.189 | 29.0 |  |
