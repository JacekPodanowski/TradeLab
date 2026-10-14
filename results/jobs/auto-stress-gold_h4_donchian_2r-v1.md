# JOB auto-stress-gold_h4_donchian_2r-v1 | backtest | gold_h4_donchian_2r@v1 | 2026-10-14 00:57 UTC | 2 runs in 8s
Q: Does gold_h4_donchian_2r@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | base | 5Y | 226 | +23.7 | +0.105 ±0.107 | screen ✓ |
| gold_h4_donchian_2r@v1 | base | 10Y | 405 | +21.9 | +0.054 ±0.081 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | base | XAUUSD | H4 | 5Y | 226 | +23.7 | +0.105 ±0.107 | 1.239 | 17.4 |  |
| gold_h4_donchian_2r@v1 | base | XAUUSD | H4 | 10Y | 405 | +21.9 | +0.054 ±0.081 | 1.117 | 30.2 |  |
