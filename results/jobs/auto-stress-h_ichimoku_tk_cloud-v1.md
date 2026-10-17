# JOB auto-stress-h_ichimoku_tk_cloud-v1 | backtest | h_ichimoku_tk_cloud@v1 | 2026-10-17 03:42 UTC | 20 runs in 49s
Q: Does h_ichimoku_tk_cloud@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3; NAS100 slippage 1.5; EURUSD slippage 6e-05; USDJPY slippage 0.009; BTCUSD slippage 30

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | base | 5Y | 3834 | +93.1 | +0.024 ±0.041 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | base | 10Y | 7282 | -93.6 | -0.013 ±0.029 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H1 | 5Y | 597 | +5.8 | +0.010 ±0.099 | 1.02 | 45.7 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H1 | 10Y | 1199 | +4.0 | +0.003 ±0.072 | 1.007 | 82.5 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H4 | 5Y | 145 | +19.0 | +0.131 ±0.231 | 1.269 | 23.1 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H4 | 10Y | 284 | +19.2 | +0.068 ±0.149 | 1.145 | 23.1 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H1 | 5Y | 640 | -37.4 | -0.058 ±0.084 | 0.88 | 47.0 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H1 | 10Y | 1279 | -155.9 | -0.122 ±0.058 | 0.767 | 155.9 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H4 | 5Y | 141 | +23.4 | +0.166 ±0.182 | 1.412 | 11.2 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H4 | 10Y | 283 | +13.0 | +0.046 ±0.124 | 1.101 | 27.3 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H1 | 5Y | 643 | -55.8 | -0.087 ±0.088 | 0.825 | 63.8 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H1 | 10Y | 1223 | -41.2 | -0.034 ±0.066 | 0.93 | 63.8 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H4 | 5Y | 157 | +1.3 | +0.008 ±0.164 | 1.018 | 12.3 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H4 | 10Y | 287 | -14.1 | -0.049 ±0.124 | 0.9 | 31.0 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H1 | 5Y | 561 | +84.8 | +0.151 ±0.126 | 1.329 | 22.0 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H1 | 10Y | 1131 | +69.5 | +0.061 ±0.080 | 1.131 | 64.9 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H4 | 5Y | 147 | +21.1 | +0.144 ±0.210 | 1.311 | 11.2 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H4 | 10Y | 281 | +34.7 | +0.124 ±0.146 | 1.268 | 14.3 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H1 | 5Y | 650 | -1.5 | -0.002 ±0.111 | 0.995 | 34.9 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H1 | 10Y | 1076 | -67.9 | -0.063 ±0.086 | 0.882 | 89.3 | ! |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H4 | 5Y | 153 | +32.4 | +0.212 ±0.261 | 1.52 | 9.2 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H4 | 10Y | 239 | +45.0 | +0.188 ±0.207 | 1.403 | 20.1 | ! |

Data warnings:
- h_ichimoku_tk_cloud@v1|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
