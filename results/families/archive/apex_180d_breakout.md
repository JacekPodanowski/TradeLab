# FAMILY apex_180d_breakout | GENERAL | versions 1/10
[GENERAL] Works on: ETHUSD, SOLUSD. Enter the next H4 open when the close is above the previous 180-day (1080-bar) high, with the 50-SMA above the 200-SMA; stop 2 ATR; move to break-even at 2R; trail the rest with the 20-bar low. Source: EstebanSP23, crypto_systematic_research (2_strategies/02_apex_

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
|apex_180d_breakout@v1|SOLUSD@H4|10Y|11|+1.21|-2.44..+4.86|2.7|n<100|
|apex_180d_breakout@v1|SOLUSD@H4|3Y|11|+1.21|-2.44..+4.86|2.7|n<100|
|apex_180d_breakout@v1|SOLUSD@H4|5Y|11|+1.21|-2.44..+4.86|2.7|n<100|
|apex_180d_breakout@v1|ETHUSD@H4|10Y|20|-0.27|-1.61..+1.06|0.7|n<100|
|apex_180d_breakout@v1|ETHUSD@H4|3Y|9|-0.58|-1.19..+0.03|0.3|n<100|
|apex_180d_breakout@v1|ETHUSD@H4|5Y|9|-0.58|-1.19..+0.03|0.3|n<100|
|apex_180d_breakout@v1|ETHUSD@H4|1Y|2|-0.80|-2.90..+1.31|0.0|n<100|
|apex_180d_breakout@v1|SOLUSD@H4|1Y|4|-0.81|-1.33..-0.30|0.0|n<100|
