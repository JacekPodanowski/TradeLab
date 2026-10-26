# JOB auto-stress-xauusd_h4_donchian-v7 | backtest | xauusd_h4_donchian@v7 | 2026-10-26 20:28 UTC | 2 runs in 16s
Q: Does xauusd_h4_donchian@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | base | 5Y | 100 | +51.7 | +0.517 ±0.241 | screen ✓ |
| xauusd_h4_donchian@v7 | base | 10Y | 160 | +48.2 | +0.301 ±0.189 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | base | XAUUSD | H4 | 5Y | 100 | +51.7 | +0.517 ±0.241 | 2.07 | 5.8 |  |
| xauusd_h4_donchian@v7 | base | XAUUSD | H4 | 10Y | 160 | +48.2 | +0.301 ±0.189 | 1.536 | 13.4 |  |
