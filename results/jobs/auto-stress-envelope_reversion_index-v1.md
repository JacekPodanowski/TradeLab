# JOB auto-stress-envelope_reversion_index-v1 | backtest | envelope_reversion_index@v1 | 2026-10-14 02:44 UTC | 6 runs in 30s
Q: Does envelope_reversion_index@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): US500 slippage 0.9; NAS100 slippage 1.5; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | base | 5Y | 193 | +7.9 | +0.041 ±0.073 | screen ✓ |
| envelope_reversion_index@v1 | base | 10Y | 342 | +8.8 | +0.026 ±0.053 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | base | US500 | H4 | 5Y | 55 | +0.1 | +0.001 ±0.146 | 1.004 | 4.5 | n<100 |
| envelope_reversion_index@v1 | base | US500 | H4 | 10Y | 104 | -2.7 | -0.026 ±0.103 | 0.907 | 7.2 |  |
| envelope_reversion_index@v1 | base | NAS100 | H4 | 5Y | 63 | +6.1 | +0.096 ±0.123 | 1.449 | 2.5 | n<100 |
| envelope_reversion_index@v1 | base | NAS100 | H4 | 10Y | 110 | +6.2 | +0.057 ±0.093 | 1.247 | 4.8 |  |
| envelope_reversion_index@v1 | base | GER40 | H4 | 5Y | 75 | +1.8 | +0.023 ±0.114 | 1.099 | 4.6 | n<100 |
| envelope_reversion_index@v1 | base | GER40 | H4 | 10Y | 128 | +5.3 | +0.041 ±0.083 | 1.195 | 4.6 |  |
