# FAMILY stagge_dax_turnaround | GENERAL | versions 1/10
[GENERAL] Works on: GER40. Long only. If the DAX is below its 34-day SMA at Monday's cash close, buy at 17:45 Europe/Berlin and hold to Wednesday 09:20. Emergency stop 200 index points; no target. This is a new-evidence variant of the failed h_turnaround_tuesday line: it replaces the down-Monday tri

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
|stagge_dax_turnaround@v1|GER40@M5|1Y|18|+0.24|-0.23..+0.72|1.6|n<100|
|stagge_dax_turnaround@v1|GER40@M5|5Y|89|+0.15|-0.03..+0.33|1.4|n<100|
|stagge_dax_turnaround@v1|GER40@M5|3Y|46|+0.14|-0.10..+0.39|1.4|n<100|
|stagge_dax_turnaround@v1|GER40@M5|10Y|182|+0.13|+0.01..+0.25|1.4|FAV|
