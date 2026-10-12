# FAMILY xrp_d1_adx_directional | GENERAL | versions 1/10
[GENERAL] Works on: XRPUSD. Only XRPUSD. Daily rule, executed here on H4 bars with the D1 bar as context (a slow strategy written on H4 with D1 context). Long when, on the daily close, +DI(8) beats -DI(8) and ADX(8) >= 37; exit when the direction flips or ADX(8) drops below 37. The source has no sto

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
|xrp_d1_adx_directional@v1|XRPUSD@H4|3Y|18|+0.91|-0.88..+2.71|5.8|n<100|
|xrp_d1_adx_directional@v1|XRPUSD@H4|5Y|30|+0.62|-0.43..+1.68|4.8|n<100|
|xrp_d1_adx_directional@v1|XRPUSD@H4|10Y|59|+0.53|-0.08..+1.15|3.4|n<100|
|xrp_d1_adx_directional@v1|XRPUSD@H4|1Y|4|-0.16|-0.87..+0.56|0.5|n<100|
