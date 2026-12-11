# FAMILY nas100_witching_day_short | GENERAL | versions 1/10
[GENERAL] Works on: NAS100. On quadruple witching days (third Friday of Mar/Jun/Sep/Dec), US index prices tend to close below the open; short at the open, cover at the close. Source: Caporale & Plastun (2023), Cogent Economics & Finance, 2000-2021.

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
|nas100_witching_day_short@v1|NAS100@H1|1Y|4|+0.15|-0.41..+0.70|2.2|n<100|
|nas100_witching_day_short@v1|NAS100@H1|10Y|40|+0.11|-0.05..+0.27|1.5|n<100|
|nas100_witching_day_short@v1|NAS100@H1|5Y|20|+0.01|-0.20..+0.22|1.0|n<100|
|nas100_witching_day_short@v1|NAS100@H1|3Y|12|0.00|-0.28..+0.27|1.0|n<100|
