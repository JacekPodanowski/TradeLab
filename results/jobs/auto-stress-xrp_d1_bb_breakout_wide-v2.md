# JOB auto-stress-xrp_d1_bb_breakout_wide-v2 | backtest | xrp_d1_bb_breakout_wide@v2 | 2026-11-01 09:08 UTC | 10 runs in 16s
Q: Does xrp_d1_bb_breakout_wide@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3; XRPUSD slippage 0.009; SOLUSD slippage 0.9; XMRUSD slippage 4.5

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | 5Y | 160 | +101.2 | +0.632 ±0.770 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | base | 10Y | 249 | +126.6 | +0.508 ±0.539 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | BTCUSD | H4 | 5Y | 41 | +27.2 | +0.665 ±0.758 | 2.198 | 7.2 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | BTCUSD | H4 | 10Y | 70 | +40.8 | +0.582 ±0.600 | 1.876 | 12.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | ETHUSD | H4 | 5Y | 40 | +14.6 | +0.365 ±0.836 | 1.509 | 8.6 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | ETHUSD | H4 | 10Y | 72 | +16.0 | +0.222 ±0.555 | 1.27 | 13.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XRPUSD | H4 | 5Y | 40 | +53.6 | +1.341 ±2.797 | 2.553 | 20.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | XRPUSD | H4 | 10Y | 68 | +64.2 | +0.944 ±1.742 | 1.979 | 23.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | SOLUSD | H4 | 5Y | 28 | +6.5 | +0.231 ±0.910 | 1.33 | 7.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | SOLUSD | H4 | 10Y | 28 | +6.5 | +0.231 ±0.910 | 1.33 | 7.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XMRUSD | H4 | 5Y | 11 | -0.7 | -0.068 ±1.132 | 0.922 | 4.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XMRUSD | H4 | 10Y | 11 | -0.7 | -0.068 ±1.132 | 0.922 | 4.6 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v2|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|base|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
