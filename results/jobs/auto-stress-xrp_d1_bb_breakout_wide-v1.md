# JOB auto-stress-xrp_d1_bb_breakout_wide-v1 | backtest | xrp_d1_bb_breakout_wide@v1 | 2026-10-18 11:21 UTC | 10 runs in 15s
Q: Does xrp_d1_bb_breakout_wide@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3; XRPUSD slippage 0.009; SOLUSD slippage 0.9; XMRUSD slippage 4.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | 5Y | 154 | +34.8 | +0.226 ±0.248 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base | 10Y | 235 | +49.3 | +0.210 ±0.193 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 5Y | 41 | +3.9 | +0.096 ±0.211 | 1.445 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 10Y | 68 | +9.4 | +0.138 ±0.182 | 1.601 | 3.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 5Y | 40 | +2.1 | +0.054 ±0.222 | 1.234 | 3.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 10Y | 70 | +0.9 | +0.013 ±0.161 | 1.045 | 5.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 5Y | 36 | +24.2 | +0.672 ±0.973 | 4.187 | 4.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 10Y | 60 | +34.5 | +0.575 ±0.685 | 2.775 | 7.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 5Y | 27 | +4.7 | +0.174 ±0.323 | 1.936 | 2.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 10Y | 27 | +4.7 | +0.174 ±0.323 | 1.936 | 2.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 5Y | 10 | -0.2 | -0.020 ±0.385 | 0.931 | 1.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 10Y | 10 | -0.2 | -0.020 ±0.385 | 0.931 | 1.7 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
