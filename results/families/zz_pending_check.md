# FAMILY zz_pending_check | GENERAL | versions 0/10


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
|zz_pending_check@v1|EURUSD@M5|3Y|3|-0.04|-0.38..+0.31|0.6|n<100|
|zz_pending_check@v1|EURUSD@M5|1Y|2|-0.10|-1.21..+1.02|0.3|n<100|
