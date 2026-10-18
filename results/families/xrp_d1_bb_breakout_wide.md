# FAMILY xrp_d1_bb_breakout_wide | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XRPUSD, SOLUSD, XMRUSD. Daily rule, executed here on H4 bars with the D1 bar as context (a slow strategy written on H4 with D1 context, as brief/how.md allows). Long when the daily close breaks above the upper Bollinger band of the 11-day mean with a 2.2 standard-

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|3Y|22|+0.97|-0.72..+2.67|6.1|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|5Y|36|+0.74|-0.30..+1.77|5.0|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|10Y|60|+0.66|-0.06..+1.38|3.2|n<100|
|xrp_d1_bb_breakout_wide@v1|SOLUSD@H4|3Y|22|+0.37|-0.04..+0.78|4.6|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|1Y|5|+0.33|-0.42..+1.08|8.2|n<100|
|xrp_d1_bb_breakout_wide@v1|SOLUSD@H4|10Y|27|+0.22|-0.13..+0.57|2.3|n<100|
|xrp_d1_bb_breakout_wide@v1|SOLUSD@H4|5Y|27|+0.22|-0.13..+0.57|2.3|n<100|
|xrp_d1_bb_breakout_wide@v1|BTCUSD@H4|10Y|68|+0.15|-0.04..+0.33|1.6|n<100|
|xrp_d1_bb_breakout_wide@v1|XMRUSD@H4|1Y|8|+0.11|-0.45..+0.67|1.5|n<100|
|xrp_d1_bb_breakout_wide@v1|ETHUSD@H4|1Y|8|+0.11|-0.40..+0.62|1.6|n<100|
|xrp_d1_bb_breakout_wide@v1|BTCUSD@H4|5Y|41|+0.10|-0.12..+0.32|1.5|n<100|
|xrp_d1_bb_breakout_wide@v1|SOLUSD@H4|1Y|6|+0.09|-0.14..+0.32|2.2|n<100|
|xrp_d1_bb_breakout_wide@v1|ETHUSD@H4|5Y|40|+0.06|-0.17..+0.29|1.3|n<100|
|xrp_d1_bb_breakout_wide@v1|ETHUSD@H4|3Y|28|+0.05|-0.25..+0.35|1.2|n<100|
|xrp_d1_bb_breakout_wide@v1|BTCUSD@H4|3Y|29|+0.04|-0.16..+0.24|1.2|n<100|
|xrp_d1_bb_breakout_wide@v1|ETHUSD@H4|10Y|70|+0.03|-0.14..+0.19|1.1|n<100|
|xrp_d1_bb_breakout_wide@v1|XMRUSD@H4|10Y|10|+0.02|-0.42..+0.46|1.1|n<100|
|xrp_d1_bb_breakout_wide@v1|XMRUSD@H4|3Y|10|+0.02|-0.42..+0.46|1.1|n<100|
|xrp_d1_bb_breakout_wide@v1|XMRUSD@H4|5Y|10|+0.02|-0.42..+0.46|1.1|n<100|
|xrp_d1_bb_breakout_wide@v1|BTCUSD@H4|1Y|9|-0.07|-0.29..+0.14|0.6|n<100|
