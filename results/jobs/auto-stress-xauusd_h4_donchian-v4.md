# JOB auto-stress-xauusd_h4_donchian-v4 | backtest | xauusd_h4_donchian@v4 | 2026-10-11 17:27 UTC | 2 runs in 19s
Q: Does xauusd_h4_donchian@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v4 | base | 5Y | 156 | +48.0 | +0.308 ±0.192 | screen ✓ |
| xauusd_h4_donchian@v4 | base | 10Y | 291 | +36.6 | +0.126 ±0.138 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v4 | base | XAUUSD | H4 | 5Y | 156 | +48.0 | +0.308 ±0.192 | 1.552 | 11.4 |  |
| xauusd_h4_donchian@v4 | base | XAUUSD | H4 | 10Y | 291 | +36.6 | +0.126 ±0.138 | 1.201 | 28.0 |  |
