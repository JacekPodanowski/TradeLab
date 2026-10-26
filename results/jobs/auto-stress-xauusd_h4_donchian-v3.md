# JOB auto-stress-xauusd_h4_donchian-v3 | backtest | xauusd_h4_donchian@v3 | 2026-10-26 20:27 UTC | 2 runs in 10s
Q: Does xauusd_h4_donchian@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v3 | base | 5Y | 118 | +22.4 | +0.190 ±0.289 | screen ✓ |
| xauusd_h4_donchian@v3 | base | 10Y | 224 | +30.0 | +0.134 ±0.218 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v3 | base | XAUUSD | H4 | 5Y | 118 | +22.4 | +0.190 ±0.289 | 1.348 | 20.8 |  |
| xauusd_h4_donchian@v3 | base | XAUUSD | H4 | 10Y | 224 | +30.0 | +0.134 ±0.218 | 1.236 | 26.2 |  |
