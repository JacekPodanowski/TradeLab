# JOB auto-stress-bb_rsi_mean_reversion_h4-v1 | backtest | bb_rsi_mean_reversion_h4@v1 | 2026-10-11 20:16 UTC | 4 runs in 19s
Q: Does bb_rsi_mean_reversion_h4@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): EURUSD slippage 6e-05; GBPUSD slippage 9e-05

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v1 | base | 5Y | 630 | +15.5 | +0.025 ±0.056 |  |
| bb_rsi_mean_reversion_h4@v1 | base | 10Y | 1302 | -6.6 | -0.005 ±0.040 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v1 | base | EURUSD | H4 | 5Y | 310 | +15.3 | +0.049 ±0.073 | 1.18 | 10.0 |  |
| bb_rsi_mean_reversion_h4@v1 | base | EURUSD | H4 | 10Y | 647 | -14.4 | -0.022 ±0.049 | 0.927 | 32.5 |  |
| bb_rsi_mean_reversion_h4@v1 | base | GBPUSD | H4 | 5Y | 320 | +0.1 | +0.000 ±0.084 | 1.001 | 22.7 |  |
| bb_rsi_mean_reversion_h4@v1 | base | GBPUSD | H4 | 10Y | 655 | +7.8 | +0.012 ±0.064 | 1.03 | 22.7 |  |
