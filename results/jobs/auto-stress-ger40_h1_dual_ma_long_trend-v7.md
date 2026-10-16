# JOB auto-stress-ger40_h1_dual_ma_long_trend-v7 | backtest | ger40_h1_dual_ma_long_trend@v7 | 2026-10-16 06:49 UTC | 2 runs in 59s
Q: Does ger40_h1_dual_ma_long_trend@v7 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v7 | base | 5Y | 300 | +73.9 | +0.246 ±0.140 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | base | 10Y | 642 | +69.2 | +0.108 ±0.084 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 5Y | 300 | +73.9 | +0.246 ±0.140 | 1.529 | 10.2 |  |
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 10Y | 642 | +69.2 | +0.108 ±0.084 | 1.238 | 17.5 |  |
