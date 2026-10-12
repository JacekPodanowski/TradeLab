# JOB auto-stress-xauusd_d1_regime_pullback-v1 | backtest | xauusd_d1_regime_pullback@v1 | 2026-10-12 00:17 UTC | 2 runs in 20s
Q: Does xauusd_d1_regime_pullback@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | base | 5Y | 242 | +9.3 | +0.038 ±0.035 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | base | 10Y | 526 | +2.0 | +0.004 ±0.017 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | base | XAUUSD | H4 | 5Y | 242 | +9.3 | +0.038 ±0.035 | 2.224 | 1.5 |  |
| xauusd_d1_regime_pullback@v1 | base | XAUUSD | H4 | 10Y | 526 | +2.0 | +0.004 ±0.017 | 1.106 | 8.3 |  |
