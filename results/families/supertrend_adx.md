# FAMILY supertrend_adx | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, NAS100, XAUUSD, XTIUSD. Enter when Supertrend flips direction and ADX shows a trend. Initial stop at the Supertrend line, which then trails the position; exit on the opposite flip. Holds up to 48 hours.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|supertrend_adx@v1|★|7|0|-0.70|-|0.0|-4.9|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|supertrend_adx@v1|BTCUSD@M15|1|-0.26|-|n<100|
|supertrend_adx@v1|XAUUSD@M15|1|-0.67|-|n<100|
|supertrend_adx@v1|XTIUSD@M30|2|-0.71|-|n<100|
|supertrend_adx@v1|XTIUSD@M15|2|-0.79|-|n<100|
|supertrend_adx@v1|XTIUSD@H1|1|-0.96|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|supertrend_adx@v1|OFFLINE_SL|1|-0.96|
|supertrend_adx@v1|OFFLINE_TRAIL|3|-0.43|
|supertrend_adx@v1|SL|1|-1.00|
|supertrend_adx@v1|TRAIL|2|-0.82|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/supertrend_adx_equity.svg) ![hours](../charts/supertrend_adx_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|supertrend_adx@v1|NAS100@M15|3Y|382|+0.11|+0.04..+0.18|1.4|FAV|
|supertrend_adx@v1|NAS100@M15|1Y|111|+0.08|-0.04..+0.20|1.3|OPEN|
|supertrend_adx@v1|NAS100@M15|5Y|636|+0.07|+0.01..+0.13|1.2|FAV|
|supertrend_adx@v1|NAS100@H1|1Y|55|+0.03|-0.05..+0.12|1.3|n<100|
|supertrend_adx@v1|NAS100@M30|1Y|88|+0.03|-0.07..+0.13|1.2|n<100|
|supertrend_adx@v1|NAS100@H1|3Y|153|+0.02|-0.04..+0.09|1.1|OPEN|
|supertrend_adx@v1|NAS100@M15|10Y|1277|+0.01|-0.03..+0.05|1.0|OPEN|
|supertrend_adx@v1|NAS100@M30|3Y|272|+0.01|-0.05..+0.07|1.0|OPEN|
|supertrend_adx@v1|XTIUSD@M30|1Y|146|0.00|-0.17..+0.17|1.0|OPEN|
|supertrend_adx@v1|BTCUSD@M15|3Y|872|0.00|-0.07..+0.07|1.0|OPEN|
|supertrend_adx@v1|BTCUSD@M15|1Y|347|-0.01|-0.12..+0.10|1.0|OPEN|
|supertrend_adx@v1|XTIUSD@M30|3Y|462|-0.05|-0.13..+0.04|0.9|OPEN|
|supertrend_adx@v1|BTCUSD@H1|1Y|97|-0.06|-0.24..+0.12|0.9|n<100|
|supertrend_adx@v1|XAUUSD@M30|3Y|368|-0.06|-0.15..+0.02|0.8|OPEN|
|supertrend_adx@v1|XAUUSD@M30|1Y|124|-0.07|-0.19..+0.06|0.8|OPEN|
|supertrend_adx@v1|XAUUSD@M15|1Y|212|-0.07|-0.18..+0.04|0.8|OPEN|
|supertrend_adx@v1|XAUUSD@M15|3Y|704|-0.08|-0.15..-0.02|0.8|AVOID|
|supertrend_adx@v1|BTCUSD@H1|3Y|254|-0.09|-0.19..0.00|0.8|OPEN|
|supertrend_adx@v1|BTCUSD@M30|3Y|458|-0.09|-0.16..-0.03|0.8|AVOID|
|supertrend_adx@v1|XAUUSD@H1|3Y|194|-0.10|-0.20..+0.01|0.7|OPEN|
(+7 more → data/backtests.csv)
