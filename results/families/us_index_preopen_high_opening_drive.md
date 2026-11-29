# FAMILY us_index_preopen_high_opening_drive | GENERAL | versions 1/10
[GENERAL] Works on: NAS100. On M15, mark the pre-open high from 08:00 to 09:30 New York (the highest high of the six 15-minute bars ending at 09:30). When the 09:30-09:45 bar closes above both the previous 15-minute bar's high and that pre-open high, buy at the 09:45 open. Fixed 50-point stop, 1:3 t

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
|us_index_preopen_high_opening_drive@v1|NAS100@M15|1Y|98|+0.29|-0.01..+0.59|1.5|n<100|
|us_index_preopen_high_opening_drive@v1|NAS100@M15|3Y|281|+0.22|+0.06..+0.38|1.4|FAV|
|us_index_preopen_high_opening_drive@v1|NAS100@M15|5Y|473|+0.17|+0.05..+0.29|1.3|FAV|
|us_index_preopen_high_opening_drive@v1|NAS100@M15|10Y|1032|+0.08|+0.01..+0.14|1.2|FAV|
