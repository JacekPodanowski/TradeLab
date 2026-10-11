# JOB auto-stress-xauusd_h4_donchian-v5 | backtest | xauusd_h4_donchian@v5 | 2026-10-11 21:49 UTC | 2 runs in 10s
Q: Does xauusd_h4_donchian@v5 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | base | 5Y | 160 | +43.7 | +0.273 ±0.173 | screen ✓ |
| xauusd_h4_donchian@v5 | base | 10Y | 301 | +42.2 | +0.140 ±0.123 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v5 | base | XAUUSD | H4 | 5Y | 160 | +43.7 | +0.273 ±0.173 | 1.602 | 11.8 |  |
| xauusd_h4_donchian@v5 | base | XAUUSD | H4 | 10Y | 301 | +42.2 | +0.140 ±0.123 | 1.277 | 20.8 |  |
