# FAMILY vwap_reversion | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US30, XAUUSD. In ranging conditions (low ADX), when price closes back inside the 2-sigma VWAP band after being outside it, fade the move back toward VWAP.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|vwap_reversion@v1|★|1|100|+0.46|-|-|0.0|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|vwap_reversion@v1|XAUUSD@M15|1|+0.46|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|vwap_reversion@v1|TP|1|+0.46|

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|
|vwap_reversion@v1|1|+0.46|+0.45|+0.45|

![equity](../charts/vwap_reversion_equity.svg) ![hours](../charts/vwap_reversion_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|vwap_reversion@v1|NAS100@M5|3Y|396|+0.01|-0.08..+0.10|1.0|OPEN|
|vwap_reversion@v1|NAS100@M5|5Y|644|0.00|-0.07..+0.07|1.0|OPEN|
|vwap_reversion@v1|XAUUSD@M15|1Y|261|0.00|-0.09..+0.08|1.0|OPEN|
|vwap_reversion@v1|NAS100@M15|3Y|409|-0.01|-0.07..+0.06|1.0|OPEN|
|vwap_reversion@v1|XAUUSD@M5|1Y|256|-0.01|-0.11..+0.09|1.0|OPEN|
|vwap_reversion@v1|NAS100@M15|1Y|134|-0.02|-0.13..+0.10|0.9|OPEN|
|vwap_reversion@v1|NAS100@M5|10Y|1309|-0.08|-0.12..-0.03|0.8|AVOID|
|vwap_reversion@v1|XAUUSD@M15|3Y|759|-0.09|-0.14..-0.04|0.7|AVOID|
|vwap_reversion@v1|NAS100@M5|1Y|131|-0.10|-0.26..+0.05|0.8|OPEN|
|vwap_reversion@v1|XAUUSD@M5|3Y|796|-0.11|-0.16..-0.05|0.8|AVOID|
