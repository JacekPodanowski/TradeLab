# FAMILY index_orb | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US30. After the first 5-minute bar of the New York cash session, enter in the direction of that bar (bullish -> long, bearish -> short). Stop beyond the opposite end of the bar, target 10R, otherwise exit at the close. Based on Zarattini, Barbon & Aziz (2023). v2: no trad

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|index_orb@v1|✕|3|0|-0.94|-1.27..-0.61|0.0|-2.8|-|n<100|
|index_orb@v2|★|1|0|-1.07|-|0.0|-1.1|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|index_orb@v1|NAS100@M5|3|-0.94|-1.27..-0.61|n<100|
|index_orb@v2|NAS100@M5|1|-1.07|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|index_orb@v1|FLATTEN|1|-0.72|
|index_orb@v1|SL|2|-1.05|
|index_orb@v2|SL|1|-1.07|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|index_orb@v1|3|-0.94|-1.01|-0.84|+0.19|+0.01|+0.29|
|index_orb@v2|1|-1.07|-1.02|-1.02|-|-|-|

![equity](../charts/index_orb_equity.svg) ![hours](../charts/index_orb_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|index_orb@v2|NAS100@M5|10Y|1676|+0.16|+0.06..+0.25|1.2|FAV|
|index_orb@v2|NAS100@M5|5Y|860|+0.15|+0.03..+0.28|1.2|FAV|
|index_orb@v1|NAS100@M5|10Y|1687|+0.15|+0.06..+0.24|1.2|FAV|
|index_orb@v1|NAS100@M5|5Y|868|+0.14|+0.02..+0.27|1.2|FAV|
|index_orb@v2|NAS100@M5|3Y|508|+0.13|-0.03..+0.29|1.2|OPEN|
|index_orb@v1|NAS100@M5|3Y|514|+0.12|-0.04..+0.27|1.2|OPEN|
|index_orb@v2|NAS100@M5|1Y|170|+0.12|-0.13..+0.37|1.2|OPEN|
|index_orb@v1|NAS100@M5|1Y|172|+0.10|-0.14..+0.35|1.2|OPEN|
