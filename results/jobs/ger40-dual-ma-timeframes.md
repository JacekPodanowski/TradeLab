# JOB ger40-dual-ma-timeframes | backtest | ger40_h1_dual_ma_long_trend@v1 | 2026-10-12 12:43 UTC | 6 runs in 18s
Q: Does ger40_h1_dual_ma_long_trend@v1 keep its edge on GER40 M30 and M15?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base | 3Y | 659 | +83.9 | +0.127 ±0.087 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | base | 5Y | 1117 | +71.5 | +0.064 ±0.065 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | base | 10Y | 2230 | +125.9 | +0.056 ±0.043 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | M30 | 3Y | 322 | +44.3 | +0.137 ±0.125 | 1.268 | 14.9 |  |
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | M30 | 5Y | 551 | +21.0 | +0.038 ±0.092 | 1.071 | 34.7 |  |
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | M30 | 10Y | 1085 | +41.5 | +0.038 ±0.062 | 1.077 | 35.2 |  |
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | M15 | 3Y | 337 | +39.6 | +0.117 ±0.121 | 1.231 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | M15 | 5Y | 566 | +50.5 | +0.089 ±0.093 | 1.172 | 16.6 |  |
| ger40_h1_dual_ma_long_trend@v1 | base | GER40 | M15 | 10Y | 1145 | +84.4 | +0.074 ±0.061 | 1.154 | 16.6 |  |
