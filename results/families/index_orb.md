# FAMILY index_orb | GENERAL | versions 4/10
[GENERAL] Works on: NAS100, US30. After the first 5-minute bar of the New York cash session, enter in the direction of that bar (bullish -> long, bearish -> short). Stop beyond the opposite end of the bar, target 10R, otherwise exit at the close. Based on Zarattini, Barbon & Aziz (2023). v2: no trad

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|index_orb@v1|✕|3|0|-0.94|-1.27..-0.61|0.0|-2.8|-|n<100|
|index_orb@v2|✕|4|75|+2.99|-2.86..+8.85|12.2|-1.1|-|n<100|
|index_orb@v4|◆|4|50|+2.57|-3.59..+8.72|6.0|-2.0|-|n<100|
|index_orb@v5|★|1|0|-1.08|-|0.0|-1.1|-|n<100|
|index_orb@v7|◆|1|0|-1.04|-|0.0|-1.0|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|index_orb@v2|NAS100@M5|4|+2.99|-2.86..+8.85|n<100|
|index_orb@v4|NAS100@M5|4|+2.57|-3.59..+8.72|n<100|
|index_orb@v1|NAS100@M5|3|-0.94|-1.27..-0.61|n<100|
|index_orb@v7|NAS100@M5|1|-1.04|-|n<100|
|index_orb@v5|NAS100@M5|1|-1.08|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|index_orb@v1|FLATTEN|1|-0.72|
|index_orb@v1|SL|2|-1.05|
|index_orb@v2|FLATTEN|2|+1.42|
|index_orb@v2|SL|1|-1.07|
|index_orb@v2|TP|1|+10.20|
|index_orb@v4|FLATTEN|1|+2.25|
|index_orb@v4|SL|2|-1.02|
|index_orb@v4|TP|1|+10.06|
|index_orb@v5|SL|1|-1.08|
|index_orb@v7|SL|1|-1.04|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|index_orb@v1|3|-0.94|-1.01|-0.84|+0.19|+0.01|+0.29|
|index_orb@v2|4|+2.99|+4.65|+3.03|+4.98|+6.54|+4.97|
|index_orb@v4|4|+2.57|+1.76|+2.60|+5.23|+5.53|+5.21|
|index_orb@v5|1|-1.08|-1.01|-1.01|-|-|-|
|index_orb@v7|1|-1.04|-1.01|-1.01|-|-|-|

![equity](../charts/index_orb_equity.svg) ![hours](../charts/index_orb_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|index_orb@v7|NAS100@M5|1Y|50|+0.83|+0.28..+1.38|2.7|n<100|
|index_orb@v7|NAS100@M5|3Y|160|+0.69|+0.36..+1.02|2.1|FAV|
|index_orb@v7|NAS100@M5|5Y|261|+0.60|+0.35..+0.86|2.0|FAV|
|index_orb@v6|NAS100@M5|1Y|76|+0.48|+0.06..+0.89|1.8|n<100|
|index_orb@v7|NAS100@M5|10Y|464|+0.46|+0.27..+0.65|1.7|FAV|
|index_orb@v6|NAS100@M5|3Y|257|+0.35|+0.11..+0.58|1.5|FAV|
|index_orb@v6|NAS100@M5|10Y|706|+0.32|+0.18..+0.47|1.5|FAV|
|index_orb@v6|NAS100@M5|5Y|400|+0.32|+0.14..+0.50|1.5|FAV|
|index_orb@v5|NAS100@M5|10Y|1116|+0.22|+0.11..+0.34|1.3|FAV|
|index_orb@v5|NAS100@M5|5Y|628|+0.19|+0.05..+0.34|1.3|FAV|
|index_orb@v5|NAS100@M5|3Y|428|+0.16|-0.02..+0.33|1.2|OPEN|
|index_orb@v2|NAS100@M5|10Y|1676|+0.16|+0.06..+0.25|1.2|FAV|
|index_orb@v2|NAS100@M5|5Y|860|+0.15|+0.03..+0.28|1.2|FAV|
|index_orb@v4|NAS100@M5|10Y|1676|+0.15|+0.06..+0.24|1.2|FAV|
|index_orb@v4|NAS100@M5|5Y|860|+0.15|+0.03..+0.27|1.2|FAV|
|index_orb@v1|NAS100@M5|10Y|1687|+0.15|+0.06..+0.24|1.2|FAV|
|index_orb@v3|NAS100@M5|1Y|170|+0.15|-0.10..+0.40|1.2|OPEN|
|index_orb@v1|NAS100@M5|5Y|868|+0.14|+0.02..+0.27|1.2|FAV|
|index_orb@v3|NAS100@M5|5Y|860|+0.14|+0.02..+0.26|1.2|FAV|
|index_orb@v3|NAS100@M5|10Y|1675|+0.14|+0.05..+0.23|1.2|FAV|
(+8 more → data/backtests.csv)
