# FAMILY apex_180d_breakout_wide | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XRPUSD, SOLUSD, XMRUSD, XAUUSD, XAGUSD, NAS100, US500, GER40, UK100, JP225. Enter the next H4 open when the close is above the previous 180-day (1080-bar) high, with the 50-SMA above the 200-SMA; stop 2 ATR; move to break-even at 2R; trail the rest with the 20-bar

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
|apex_180d_breakout_wide@v1|XAGUSD@H4|1Y|5|+7.73|-4.82..+20.29|27.8|n<100|
|apex_180d_breakout_wide@v1|XAGUSD@H4|3Y|9|+3.96|-2.46..+10.37|8.9|n<100|
|apex_180d_breakout_wide@v1|XAGUSD@H4|5Y|9|+3.96|-2.46..+10.37|8.9|n<100|
|apex_180d_breakout_wide@v1|XRPUSD@H4|3Y|4|+3.91|-7.73..+15.56|6.1|n<100|
|apex_180d_breakout_wide@v1|XAGUSD@H4|10Y|14|+3.66|-0.80..+8.12|7.9|n<100|
|apex_180d_breakout_wide@v1|XRPUSD@H4|5Y|6|+2.31|-4.32..+8.94|3.8|n<100|
|apex_180d_breakout_wide@v1|UK100@H4|1Y|6|+2.08|-2.21..+6.37|5.9|n<100|
|apex_180d_breakout_wide@v1|XRPUSD@H4|10Y|7|+1.96|-3.49..+7.40|3.7|n<100|
|apex_180d_breakout_wide@v1|XAUUSD@H4|1Y|6|+1.50|-2.50..+5.49|4.8|n<100|
|apex_180d_breakout_wide@v1|JP225@H4|3Y|13|+1.36|-0.80..+3.52|2.9|n<100|
|apex_180d_breakout_wide@v1|JP225@H4|5Y|13|+1.36|-0.80..+3.52|2.9|n<100|
|apex_180d_breakout_wide@v1|XAUUSD@H4|3Y|15|+1.33|-0.41..+3.07|3.5|n<100|
|apex_180d_breakout_wide@v1|SOLUSD@H4|10Y|11|+1.21|-2.44..+4.86|2.7|n<100|
|apex_180d_breakout_wide@v1|SOLUSD@H4|3Y|11|+1.21|-2.44..+4.86|2.7|n<100|
|apex_180d_breakout_wide@v1|SOLUSD@H4|5Y|11|+1.21|-2.44..+4.86|2.7|n<100|
|apex_180d_breakout_wide@v1|BTCUSD@H4|10Y|26|+1.15|-0.66..+2.95|2.3|n<100|
|apex_180d_breakout_wide@v1|JP225@H4|10Y|28|+0.90|-0.37..+2.16|2.1|n<100|
|apex_180d_breakout_wide@v1|BTCUSD@H4|3Y|14|+0.70|-0.82..+2.23|2.0|n<100|
|apex_180d_breakout_wide@v1|XAUUSD@H4|5Y|21|+0.64|-0.64..+1.91|1.9|n<100|
|apex_180d_breakout_wide@v1|JP225@H4|1Y|8|+0.59|-2.12..+3.31|1.8|n<100|
(+28 more → data/backtests.csv)
