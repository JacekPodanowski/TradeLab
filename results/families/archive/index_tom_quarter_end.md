# FAMILY index_tom_quarter_end | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100, GER40. Long the index around the turn of the month (last trading day and the first three trading days) but only when the month is a quarter-close (March, September) or, stronger, a semi-year close (June, December). New evidence refines the all-month turn-of-month (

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
|index_tom_quarter_end@v1|GER40@H1|1Y|4|+0.79|-1.28..+2.87|3.7|n<100|
|index_tom_quarter_end@v1|NAS100@H1|1Y|5|+0.31|-0.80..+1.41|2.2|n<100|
|index_tom_quarter_end@v1|US500@H1|1Y|5|+0.27|-0.99..+1.53|1.6|n<100|
|index_tom_quarter_end@v1|GER40@H1|10Y|47|+0.24|-0.06..+0.54|1.7|n<100|
|index_tom_quarter_end@v1|GER40@H1|5Y|25|+0.09|-0.30..+0.49|1.2|n<100|
|index_tom_quarter_end@v1|GER40@H1|3Y|13|+0.08|-0.50..+0.67|1.2|n<100|
|index_tom_quarter_end@v1|NAS100@H1|10Y|48|+0.02|-0.23..+0.27|1.1|n<100|
|index_tom_quarter_end@v1|US500@H1|10Y|49|+0.02|-0.23..+0.28|1.0|n<100|
|index_tom_quarter_end@v1|NAS100@H1|5Y|26|-0.14|-0.46..+0.19|0.7|n<100|
|index_tom_quarter_end@v1|US500@H1|5Y|27|-0.16|-0.53..+0.21|0.7|n<100|
|index_tom_quarter_end@v1|NAS100@H1|3Y|16|-0.20|-0.64..+0.24|0.6|n<100|
|index_tom_quarter_end@v1|US500@H1|3Y|16|-0.30|-0.77..+0.16|0.5|n<100|
