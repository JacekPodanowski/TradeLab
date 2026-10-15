# JOB gold-bear-2020-22 | backtest | golden_master@v7, xauusd_h4_donchian@v1, xauusd_h4_breakout_ema@v1, keltner_breakout@v6, supertrend_ema200_trend@v9 | 2026-10-15 00:41 UTC | 7 runs in 7s
Q: How do the long-only gold rules do in gold's fall from August 2020 to September 2022?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v7 | base | 2020-08-07..2022-09-30 | 84 | -10.0 | -0.118 ±0.290 | n<100 |
| xauusd_h4_donchian@v1 | base | 2020-08-07..2022-09-30 | 47 | -10.7 | -0.227 ±0.312 | n<100 |
| xauusd_h4_breakout_ema@v1 | base | 2020-08-07..2022-09-30 | 48 | -9.2 | -0.191 ±0.291 | n<100 |
| keltner_breakout@v6 | base | 2020-08-07..2022-09-30 | 133 | -35.8 | -0.269 ±0.163 |  |
| supertrend_ema200_trend@v9 | base | 2020-08-07..2022-09-30 | 255 | -4.6 | -0.018 ±0.105 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | base | XAUUSD | H1 | 2020-08-07..2022-09-30 | 84 | -10.0 | -0.118 ±0.290 | 0.828 | 19.4 | n<100 |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 47 | -10.7 | -0.227 ±0.312 | 0.693 | 16.8 | n<100 |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 48 | -9.2 | -0.191 ±0.291 | 0.716 | 14.1 | n<100 |
| keltner_breakout@v6 | base | XAUUSD | H1 | 2020-08-07..2022-09-30 | 108 | -24.9 | -0.231 ±0.191 | 0.634 | 29.3 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 25 | -10.9 | -0.437 ±0.257 | 0.29 | 11.7 | n<100 |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 2020-08-07..2022-09-30 | 178 | -4.0 | -0.023 ±0.130 | 0.943 | 20.1 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 77 | -0.5 | -0.007 ±0.178 | 0.981 | 7.5 | n<100 |
