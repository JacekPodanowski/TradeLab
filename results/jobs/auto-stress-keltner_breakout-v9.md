# JOB auto-stress-keltner_breakout-v9 | backtest | keltner_breakout@v9 | 2026-10-17 01:13 UTC | 20 runs in 151s
Q: Does keltner_breakout@v9 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 1212 | +142.6 | +0.118 ±0.080 | screen ✓ |
| keltner_breakout@v9 | base | 10Y | 2205 | +166.4 | +0.075 ±0.058 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | BTCUSD | H1 | 5Y | 172 | +22.5 | +0.131 ±0.252 | 1.25 | 16.3 |  |
| keltner_breakout@v9 | base | BTCUSD | H1 | 10Y | 287 | +38.5 | +0.134 ±0.195 | 1.243 | 16.3 | ! |
| keltner_breakout@v9 | base | BTCUSD | H4 | 5Y | 50 | +32.1 | +0.641 ±0.547 | 2.183 | 3.6 | n<100 |
| keltner_breakout@v9 | base | BTCUSD | H4 | 10Y | 104 | +46.8 | +0.450 ±0.340 | 1.838 | 6.2 | ! |
| keltner_breakout@v9 | base | XAUUSD | H1 | 5Y | 245 | +0.2 | +0.001 ±0.156 | 1.002 | 44.8 |  |
| keltner_breakout@v9 | base | XAUUSD | H1 | 10Y | 382 | +22.2 | +0.058 ±0.139 | 1.106 | 47.1 |  |
| keltner_breakout@v9 | base | XAUUSD | H4 | 5Y | 93 | +7.5 | +0.081 ±0.221 | 1.197 | 12.2 | n<100 |
| keltner_breakout@v9 | base | XAUUSD | H4 | 10Y | 137 | +22.6 | +0.165 ±0.210 | 1.379 | 13.7 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 5Y | 241 | +39.6 | +0.164 ±0.188 | 1.31 | 23.4 |  |
| keltner_breakout@v9 | base | NAS100 | H1 | 10Y | 469 | +21.2 | +0.045 ±0.120 | 1.084 | 34.5 |  |
| keltner_breakout@v9 | base | NAS100 | H4 | 5Y | 84 | +8.0 | +0.095 ±0.210 | 1.231 | 9.9 | n<100 |
| keltner_breakout@v9 | base | NAS100 | H4 | 10Y | 154 | +4.7 | +0.031 ±0.152 | 1.069 | 9.9 |  |
| keltner_breakout@v9 | base | XTIUSD | H1 | 5Y | 86 | -17.1 | -0.199 ±0.225 | 0.666 | 22.6 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H1 | 10Y | 187 | -40.5 | -0.216 ±0.149 | 0.642 | 45.1 | ! |
| keltner_breakout@v9 | base | XTIUSD | H4 | 5Y | 20 | +7.6 | +0.381 ±0.923 | 1.747 | 5.4 | n<100 |
| keltner_breakout@v9 | base | XTIUSD | H4 | 10Y | 58 | -3.4 | -0.058 ±0.358 | 0.895 | 17.6 | n<100 ! |
| keltner_breakout@v9 | base | GER40 | H1 | 5Y | 162 | +31.8 | +0.196 ±0.245 | 1.373 | 15.2 |  |
| keltner_breakout@v9 | base | GER40 | H1 | 10Y | 320 | +40.4 | +0.126 ±0.159 | 1.234 | 15.2 |  |
| keltner_breakout@v9 | base | GER40 | H4 | 5Y | 59 | +10.4 | +0.175 ±0.312 | 1.36 | 7.9 | n<100 |
| keltner_breakout@v9 | base | GER40 | H4 | 10Y | 107 | +13.8 | +0.129 ±0.216 | 1.271 | 8.3 |  |

Data warnings:
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
