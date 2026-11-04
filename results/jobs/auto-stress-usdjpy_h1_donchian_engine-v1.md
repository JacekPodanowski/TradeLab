# JOB auto-stress-usdjpy_h1_donchian_engine-v1 | backtest | usdjpy_h1_donchian_engine@v1 | 2026-11-04 00:32 UTC | 2 runs in 7s
Q: Does usdjpy_h1_donchian_engine@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): USDJPY slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | 5Y | 332 | +135.3 | +0.408 ±0.193 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | base | 10Y | 638 | +169.1 | +0.265 ±0.138 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 5Y | 332 | +135.3 | +0.408 ±0.193 | 1.661 | 14.8 |  |
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 10Y | 638 | +169.1 | +0.265 ±0.138 | 1.401 | 24.6 |  |
