# FAMILY xrp_d1_adx_directional_wide | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XRPUSD, SOLUSD, XMRUSD. Daily rule, executed here on H4 bars with the D1 bar as context (a slow strategy written on H4 with D1 context). Long when, on the daily close, +DI(8) beats -DI(8) and ADX(8) >= 37; exit when the direction flips or ADX(8) drops below 37. Th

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
|xrp_d1_adx_directional_wide@v1|XRPUSD@H4|3Y|18|+0.91|-0.88..+2.71|5.8|n<100|
|xrp_d1_adx_directional_wide@v1|XRPUSD@H4|5Y|30|+0.62|-0.43..+1.68|4.8|n<100|
|xrp_d1_adx_directional_wide@v1|XRPUSD@H4|10Y|59|+0.53|-0.08..+1.15|3.4|n<100|
|xrp_d1_adx_directional_wide@v1|BTCUSD@H4|5Y|32|+0.16|-0.10..+0.43|1.9|n<100|
|xrp_d1_adx_directional_wide@v1|BTCUSD@H4|10Y|61|+0.13|-0.04..+0.31|1.7|n<100|
|xrp_d1_adx_directional_wide@v1|ETHUSD@H4|3Y|22|+0.11|-0.19..+0.42|1.6|n<100|
|xrp_d1_adx_directional_wide@v1|BTCUSD@H4|3Y|22|+0.11|-0.23..+0.45|1.6|n<100|
|xrp_d1_adx_directional_wide@v1|ETHUSD@H4|5Y|38|+0.05|-0.16..+0.26|1.2|n<100|
|xrp_d1_adx_directional_wide@v1|ETHUSD@H4|10Y|60|+0.03|-0.13..+0.19|1.1|n<100|
|xrp_d1_adx_directional_wide@v1|SOLUSD@H4|3Y|26|+0.01|-0.28..+0.30|1.0|n<100|
|xrp_d1_adx_directional_wide@v1|SOLUSD@H4|10Y|32|0.00|-0.25..+0.25|1.0|n<100|
|xrp_d1_adx_directional_wide@v1|SOLUSD@H4|5Y|32|0.00|-0.25..+0.25|1.0|n<100|
|xrp_d1_adx_directional_wide@v1|ETHUSD@H4|1Y|9|-0.13|-0.44..+0.18|0.5|n<100|
|xrp_d1_adx_directional_wide@v1|XRPUSD@H4|1Y|4|-0.16|-0.87..+0.56|0.5|n<100|
|xrp_d1_adx_directional_wide@v1|SOLUSD@H4|1Y|9|-0.21|-0.32..-0.10|0.0|n<100|
|xrp_d1_adx_directional_wide@v1|BTCUSD@H4|1Y|5|-0.24|-0.64..+0.15|0.1|n<100|
|xrp_d1_adx_directional_wide@v1|XMRUSD@H4|10Y|8|-0.31|-0.75..+0.13|0.3|n<100|
|xrp_d1_adx_directional_wide@v1|XMRUSD@H4|1Y|8|-0.31|-0.75..+0.13|0.3|n<100|
|xrp_d1_adx_directional_wide@v1|XMRUSD@H4|3Y|8|-0.31|-0.75..+0.13|0.3|n<100|
|xrp_d1_adx_directional_wide@v1|XMRUSD@H4|5Y|8|-0.31|-0.75..+0.13|0.3|n<100|
