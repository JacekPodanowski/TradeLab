# JOB auto-stress-stoch_daily_breakout_xauusd_h1-v1 | backtest | stoch_daily_breakout_xauusd_h1@v1 | 2026-10-14 00:57 UTC | 2 runs in 7s
Q: Does stoch_daily_breakout_xauusd_h1@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | base | 5Y | 344 | +16.2 | +0.047 ±0.068 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | base | 10Y | 659 | +4.5 | +0.007 ±0.047 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | base | XAUUSD | H1 | 5Y | 344 | +16.2 | +0.047 ±0.068 | 1.148 | 13.8 |  |
| stoch_daily_breakout_xauusd_h1@v1 | base | XAUUSD | H1 | 10Y | 659 | +4.5 | +0.007 ±0.047 | 1.021 | 26.9 |  |
