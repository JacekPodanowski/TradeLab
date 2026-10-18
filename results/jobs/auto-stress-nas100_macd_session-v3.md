# JOB auto-stress-nas100_macd_session-v3 | backtest | nas100_macd_session@v3 | 2026-10-18 00:37 UTC | 2 runs in 10s
Q: Does nas100_macd_session@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | base | 5Y | 187 | +23.3 | +0.124 ±0.120 | screen ✓ |
| nas100_macd_session@v3 | base | 10Y | 337 | +23.5 | +0.070 ±0.087 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | base | NAS100 | H1 | 5Y | 187 | +23.3 | +0.124 ±0.120 | 1.303 | 7.4 |  |
| nas100_macd_session@v3 | base | NAS100 | H1 | 10Y | 337 | +23.5 | +0.070 ±0.087 | 1.163 | 14.2 |  |
