# FAMILY nas100_midday_long | GENERAL | versions 1/10
[GENERAL] Works on: NAS100. Long only between 11:00 and 14:45 America/New_York, flat before 11:00 and from 14:45, one position, no stop, out by window end, nothing held overnight. Source: RVJIM/HFT-Quantitative-Trading-Strategies (MIT), scripts/final/ichimoku_NQ_SP_group1.R: the coded Ichimoku trigg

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
|nas100_midday_long@v1|NAS100@M15|3Y|770|+0.03|-0.02..+0.08|1.1|OPEN|
|nas100_midday_long@v1|NAS100@H1|3Y|771|+0.03|0.00..+0.06|1.2|FAV|
|nas100_midday_long@v1|NAS100@M15|5Y|1286|+0.02|-0.02..+0.06|1.1|OPEN|
|nas100_midday_long@v1|NAS100@H1|1Y|257|+0.02|-0.03..+0.07|1.1|OPEN|
|nas100_midday_long@v1|NAS100@H1|5Y|1288|+0.01|-0.01..+0.04|1.1|OPEN|
|nas100_midday_long@v1|NAS100@M15|1Y|257|0.00|-0.08..+0.08|1.0|OPEN|
|nas100_midday_long@v1|NAS100@M15|10Y|2568|0.00|-0.03..+0.03|1.0|OPEN|
|nas100_midday_long@v1|NAS100@H1|10Y|2576|-0.01|-0.02..+0.01|1.0|OPEN|
