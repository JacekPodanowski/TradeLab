# JOB auto-stress-ger40_h1_dual_ma_long_trend-v4 | backtest | ger40_h1_dual_ma_long_trend@v4 | 2026-10-13 00:33 UTC | 2 runs in 8s
Q: Does ger40_h1_dual_ma_long_trend@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v4 | base | 5Y | 271 | +5.8 | +0.021 ±0.121 |  |
| ger40_h1_dual_ma_long_trend@v4 | base | 10Y | 577 | +25.0 | +0.043 ±0.079 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v4 | base | GER40 | H1 | 5Y | 271 | +5.8 | +0.021 ±0.121 | 1.044 | 25.7 |  |
| ger40_h1_dual_ma_long_trend@v4 | base | GER40 | H1 | 10Y | 577 | +25.0 | +0.043 ±0.079 | 1.096 | 25.7 |  |
