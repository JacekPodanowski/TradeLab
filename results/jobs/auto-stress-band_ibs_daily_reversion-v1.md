# JOB auto-stress-band_ibs_daily_reversion-v1 | backtest | band_ibs_daily_reversion@v1 | 2026-10-26 20:15 UTC | 4 runs in 8s
Q: Does band_ibs_daily_reversion@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; US500 slippage 0.9

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | 5Y | 159 | +8.3 | +0.052 ±0.041 | screen ✓ |
| band_ibs_daily_reversion@v1 | base | 10Y | 289 | +9.4 | +0.032 ±0.032 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | NAS100 | H4 | 5Y | 82 | +4.8 | +0.059 ±0.051 | 1.778 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | base | NAS100 | H4 | 10Y | 152 | +8.4 | +0.055 ±0.041 | 1.668 | 2.4 |  |
| band_ibs_daily_reversion@v1 | base | US500 | H4 | 5Y | 77 | +3.5 | +0.045 ±0.066 | 1.428 | 2.0 | n<100 |
| band_ibs_daily_reversion@v1 | base | US500 | H4 | 10Y | 137 | +1.0 | +0.007 ±0.051 | 1.056 | 4.7 |  |
