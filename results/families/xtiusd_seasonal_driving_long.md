# FAMILY xtiusd_seasonal_driving_long | GENERAL | versions 1/10
[GENERAL] Works on: XTIUSD. Long-only calendar hold. Enter long on the first trading day of February and exit at the start of October, so the position is in the market February-September and flat October-January. Source: Arendas, Tkacova & Bukoven (2018), "Seasonal patterns in oil prices and their i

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
|xtiusd_seasonal_driving_long@v1|XTIUSD@H4|1Y|3|+0.49|-3.89..+4.88|1.7|n<100|
|xtiusd_seasonal_driving_long@v1|XTIUSD@H4|5Y|8|+0.48|-1.20..+2.17|1.7|n<100|
|xtiusd_seasonal_driving_long@v1|XTIUSD@H4|10Y|17|+0.40|-0.80..+1.59|1.5|n<100|
|xtiusd_seasonal_driving_long@v1|XTIUSD@H4|3Y|6|-0.02|-1.62..+1.59|1.0|n<100|
