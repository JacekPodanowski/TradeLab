# FAMILY xrp_d1_bb_breakout | GENERAL | versions 1/10
[GENERAL] Works on: XRPUSD. Only XRPUSD. Daily rule, executed here on H4 bars with the D1 bar as context (a slow strategy written on H4 with D1 context, as brief/how.md allows). Long when the daily close breaks above the upper Bollinger band of the 11-day mean with a 2.2 standard-deviation width; ex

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
|xrp_d1_bb_breakout@v1|XRPUSD@H4|3Y|22|+0.97|-0.72..+2.67|6.1|n<100|
|xrp_d1_bb_breakout@v1|XRPUSD@H4|5Y|36|+0.74|-0.30..+1.77|5.0|n<100|
|xrp_d1_bb_breakout@v1|XRPUSD@H4|10Y|60|+0.66|-0.06..+1.38|3.2|n<100|
|xrp_d1_bb_breakout@v1|XRPUSD@H4|1Y|5|+0.33|-0.42..+1.08|8.2|n<100|
