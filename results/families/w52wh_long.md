# FAMILY w52wh_long | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, XAUUSD, EURUSD. Long-only time-series proxy of George & Hwang (2004). D1 context, H4 entries. Enter at the next H4 open when the close first comes within prox (2%) of the highest close of the last 250 trading days (the entry also fires on a new high). Exit after max_hold 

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
|w52wh_long@v1|XAUUSD@H4|1Y|14|+0.34|-0.25..+0.92|2.1|n<100|
|w52wh_long@v1|XAUUSD@H4|5Y|36|+0.33|+0.05..+0.60|2.5|n<100|
|w52wh_long@v1|XAUUSD@H4|3Y|35|+0.33|+0.05..+0.61|2.5|n<100|
|w52wh_long@v1|XAUUSD@H4|10Y|63|+0.25|+0.03..+0.47|1.9|n<100|
|w52wh_long@v1|NAS100@H4|5Y|41|+0.05|-0.17..+0.26|1.1|n<100|
|w52wh_long@v1|EURUSD@H4|1Y|16|+0.04|-0.30..+0.38|1.1|n<100|
|w52wh_long@v1|EURUSD@H4|10Y|62|+0.04|-0.12..+0.19|1.1|n<100|
|w52wh_long@v1|EURUSD@H4|3Y|21|+0.01|-0.30..+0.33|1.0|n<100|
|w52wh_long@v1|NAS100@H4|10Y|102|+0.01|-0.12..+0.13|1.0|OPEN|
|w52wh_long@v1|EURUSD@H4|5Y|28|0.00|-0.25..+0.24|1.0|n<100|
|w52wh_long@v1|NAS100@H4|1Y|15|-0.10|-0.46..+0.27|0.8|n<100|
|w52wh_long@v1|NAS100@H4|3Y|29|-0.11|-0.36..+0.15|0.7|n<100|
