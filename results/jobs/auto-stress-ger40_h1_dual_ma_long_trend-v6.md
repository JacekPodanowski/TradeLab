# JOB auto-stress-ger40_h1_dual_ma_long_trend-v6 | backtest | ger40_h1_dual_ma_long_trend@v6 | 2026-10-13 12:42 UTC | 2 runs in 6s
Q: Does ger40_h1_dual_ma_long_trend@v6 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +74.5 | +0.156 ±0.106 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +85.9 | +0.090 ±0.069 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +74.5 | +0.156 ±0.106 | 1.321 | 18.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +85.9 | +0.090 ±0.069 | 1.193 | 25.4 |  |
