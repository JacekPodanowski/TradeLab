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

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|vwap_reversion@v1|1|+0.46|+0.45|+0.45|-|-|-|

![equity](../charts/vwap_reversion_equity.svg) ![hours](../charts/vwap_reversion_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|vwap_reversion@v1|XAUUSD@M15|1Y|266|+0.02|-0.05..+0.08|1.1|OPEN|
|vwap_reversion@v1|NAS100@M5|3Y|391|+0.01|-0.06..+0.09|1.0|OPEN|
|vwap_reversion@v1|NAS100@M15|3Y|396|+0.01|-0.05..+0.07|1.0|OPEN|
|vwap_reversion@v1|NAS100@M15|1Y|133|+0.01|-0.09..+0.10|1.0|OPEN|
|vwap_reversion@v1|XAUUSD@M5|1Y|264|-0.01|-0.10..+0.08|1.0|OPEN|
|vwap_reversion@v1|NAS100@M5|1Y|130|-0.04|-0.17..+0.09|0.9|OPEN|
|vwap_reversion@v1|XAUUSD@M15|3Y|765|-0.09|-0.13..-0.04|0.7|AVOID|
|vwap_reversion@v1|XAUUSD@M5|3Y|793|-0.10|-0.15..-0.06|0.8|AVOID|
