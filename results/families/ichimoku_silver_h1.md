# FAMILY ichimoku_silver_h1 | GENERAL | versions 1/10
[GENERAL] Works on: XAGUSD. H1. Strong Ichimoku: on the last closed bar the close is outside the Kumo (cloud computed 26 bars back), Tenkan crossed Kijun within 1 bar with both sloping up (long) / down (short), the Kumo is the right way round, the Chikou clears the price and the cloud of 26 bars ago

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
|ichimoku_silver_h1@v1|XAGUSD@H1|1Y|15|+0.65|+0.09..+1.22|2.9|n<100|
|ichimoku_silver_h1@v1|XAGUSD@H1|3Y|48|+0.37|+0.07..+0.67|1.9|n<100|
|ichimoku_silver_h1@v1|XAGUSD@H1|5Y|77|+0.27|+0.03..+0.50|1.6|n<100|
|ichimoku_silver_h1@v1|XAGUSD@H1|10Y|141|+0.17|+0.01..+0.34|1.4|FAV|
