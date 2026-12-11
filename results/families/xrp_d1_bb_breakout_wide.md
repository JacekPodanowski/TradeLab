# FAMILY xrp_d1_bb_breakout_wide | GENERAL | versions 2/10
[GENERAL] Works on: BTCUSD, ETHUSD, XRPUSD, SOLUSD, XMRUSD H4 with D1 context. Long only. v1 (long when the daily close breaks above the 11-day 2.2-sd Bollinger band, out when it falls back to the middle band) and one change: the stop 1.0 daily ATR under the entry close instead of 4.0; the middle-ba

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
|xrp_d1_bb_breakout_wide@v2|XRPUSD@H4|3Y|25|+2.72|-2.47..+7.90|4.6|n<100|
|xrp_d1_bb_breakout_wide@v2|XRPUSD@H4|5Y|40|+1.70|-1.50..+4.91|3.2|n<100|
|xrp_d1_bb_breakout_wide@v2|XRPUSD@H4|10Y|68|+1.33|-0.66..+3.31|2.5|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|3Y|22|+0.97|-0.72..+2.67|6.1|n<100|
|xrp_d1_bb_breakout_wide@v2|SOLUSD@H4|3Y|22|+0.86|-0.46..+2.18|2.7|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|5Y|36|+0.74|-0.30..+1.77|5.0|n<100|
|xrp_d1_bb_breakout_wide@v2|BTCUSD@H4|5Y|41|+0.69|-0.10..+1.48|2.3|n<100|
|xrp_d1_bb_breakout_wide@v2|XRPUSD@H4|1Y|6|+0.67|-1.64..+2.98|2.4|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|10Y|60|+0.66|-0.06..+1.38|3.2|n<100|
|xrp_d1_bb_breakout_wide@v2|ETHUSD@H4|1Y|8|+0.64|-1.27..+2.55|2.1|n<100|
|xrp_d1_bb_breakout_wide@v2|BTCUSD@H4|10Y|70|+0.63|+0.01..+1.24|2.0|n<100|
|xrp_d1_bb_breakout_wide@v2|ETHUSD@H4|3Y|28|+0.50|-0.64..+1.63|1.8|n<100|
|xrp_d1_bb_breakout_wide@v2|BTCUSD@H4|3Y|29|+0.50|-0.22..+1.21|2.0|n<100|
|xrp_d1_bb_breakout_wide@v2|SOLUSD@H4|10Y|28|+0.44|-0.61..+1.49|1.7|n<100|
|xrp_d1_bb_breakout_wide@v2|SOLUSD@H4|5Y|28|+0.44|-0.61..+1.49|1.7|n<100|
|xrp_d1_bb_breakout_wide@v2|ETHUSD@H4|5Y|40|+0.40|-0.46..+1.27|1.6|n<100|
|xrp_d1_bb_breakout_wide@v1|SOLUSD@H4|3Y|22|+0.37|-0.04..+0.78|4.6|n<100|
|xrp_d1_bb_breakout_wide@v1|XRPUSD@H4|1Y|5|+0.33|-0.42..+1.08|8.2|n<100|
|xrp_d1_bb_breakout_wide@v2|SOLUSD@H4|1Y|6|+0.33|-0.59..+1.25|2.0|n<100|
|xrp_d1_bb_breakout_wide@v2|ETHUSD@H4|10Y|72|+0.30|-0.28..+0.87|1.4|n<100|
(+20 more → data/backtests.csv)
