# JOB auto-stress-supertrend_ema200_trend-v3 | backtest | supertrend_ema200_trend@v3 | 2026-10-10 19:18 UTC | 8 runs in 0s
Q: Does supertrend_ema200_trend@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | 5Y | 0 | +0.0 | - | n<100 |
| supertrend_ema200_trend@v3 | base | 10Y | 0 | +0.0 | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | BTCUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | BTCUSD | H4 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H1 | 10Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 5Y | - | - | - | - | - | failed: missing |
| supertrend_ema200_trend@v3 | base | XAUUSD | H4 | 10Y | - | - | - | - | - | failed: missing |
