# JOB golden-master-gate-new-markets | backtest | golden_master@v10 | 2026-10-16 06:53 UTC | 10 runs in 103s
Q: Does golden_master v10 (with its daily SMA 200 gate) earn on silver, the indices and bitcoin?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 842 | -31.0 | -0.037 ±0.091 |  |
| golden_master@v10 | base | 10Y | 1580 | -217.3 | -0.138 ±0.063 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAGUSD | H1 | 5Y | 152 | +12.3 | +0.081 ±0.227 | 1.125 | 37.9 |  |
| golden_master@v10 | base | XAGUSD | H1 | 10Y | 276 | -41.0 | -0.149 ±0.153 | 0.793 | 73.0 |  |
| golden_master@v10 | base | NAS100 | H1 | 5Y | 181 | -24.0 | -0.132 ±0.185 | 0.8 | 25.3 |  |
| golden_master@v10 | base | NAS100 | H1 | 10Y | 361 | -40.4 | -0.112 ±0.126 | 0.826 | 40.4 |  |
| golden_master@v10 | base | US500 | H1 | 5Y | 196 | -39.1 | -0.200 ±0.164 | 0.709 | 44.1 |  |
| golden_master@v10 | base | US500 | H1 | 10Y | 404 | -105.0 | -0.260 ±0.110 | 0.634 | 105.0 |  |
| golden_master@v10 | base | GER40 | H1 | 5Y | 165 | +14.2 | +0.086 ±0.221 | 1.136 | 24.0 |  |
| golden_master@v10 | base | GER40 | H1 | 10Y | 315 | -36.4 | -0.116 ±0.144 | 0.831 | 61.9 |  |
| golden_master@v10 | base | BTCUSD | H1 | 5Y | 148 | +5.5 | +0.037 ±0.238 | 1.055 | 12.7 |  |
| golden_master@v10 | base | BTCUSD | H1 | 10Y | 224 | +5.4 | +0.024 ±0.194 | 1.034 | 19.9 | ! |

Data warnings:
- golden_master@v10|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
