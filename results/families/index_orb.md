# FAMILY index_orb | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US30. After the first 5-minute bar of the New York cash session, enter in the direction of that bar (bullish -> long, bearish -> short). Stop beyond the opposite end of the bar, target 10R, otherwise exit at the close. Based on Zarattini, Barbon & Aziz (2023).

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|index_orb@v1|★|2|0|-0.90|-2.05..+0.25|0.0|-1.8|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|index_orb@v1|NAS100@M5|2|-0.90|-2.05..+0.25|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|index_orb@v1|FLATTEN|1|-0.72|
|index_orb@v1|SL|1|-1.08|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|index_orb@v1|2|-0.90|-1.01|-0.75|+0.26|0.00|+0.36|

![equity](../charts/index_orb_equity.svg) ![hours](../charts/index_orb_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|index_orb@v1|NAS100@M5|10Y|1687|+0.15|+0.06..+0.24|1.2|FAV|
|index_orb@v1|NAS100@M5|5Y|868|+0.14|+0.02..+0.27|1.2|FAV|
|index_orb@v1|NAS100@M5|3Y|514|+0.12|-0.04..+0.27|1.2|OPEN|
|index_orb@v1|NAS100@M5|1Y|172|+0.10|-0.14..+0.35|1.2|OPEN|
