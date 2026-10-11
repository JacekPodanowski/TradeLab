# JOB auto-stress-bb_rsi_mean_reversion_h4-v2 | backtest | bb_rsi_mean_reversion_h4@v2 | 2026-10-11 21:49 UTC | 4 runs in 13s
Q: Does bb_rsi_mean_reversion_h4@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): EURUSD slippage 6e-05; GBPUSD slippage 9e-05

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | base | 5Y | 633 | +19.5 | +0.031 ±0.056 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | base | 10Y | 1319 | +6.9 | +0.005 ±0.039 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | base | EURUSD | H4 | 5Y | 311 | +15.6 | +0.050 ±0.073 | 1.183 | 10.0 |  |
| bb_rsi_mean_reversion_h4@v2 | base | EURUSD | H4 | 10Y | 650 | -15.2 | -0.023 ±0.048 | 0.923 | 33.7 |  |
| bb_rsi_mean_reversion_h4@v2 | base | GBPUSD | H4 | 5Y | 322 | +3.9 | +0.012 ±0.084 | 1.033 | 19.5 |  |
| bb_rsi_mean_reversion_h4@v2 | base | GBPUSD | H4 | 10Y | 669 | +22.1 | +0.033 ±0.062 | 1.086 | 19.5 |  |
