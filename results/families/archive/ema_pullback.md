# FAMILY ema_pullback | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, BTCUSD, EURUSD, XTIUSD. In an established trend (EMA20 > EMA50, price on the right side of the H1 200 EMA, ADX > 20), enter when a pullback touches EMA20 and the bar closes back in trend direction. Stop beyond the pullback swing, 2R target, break-even at 1R. May h

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|ema_pullback@v1|★|12|50|+0.13|-0.74..+1.01|1.3|-5.2|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|ema_pullback@v1|EURUSD@M30|1|+1.84|-|n<100|
|ema_pullback@v1|EURUSD@M15|1|+1.83|-|n<100|
|ema_pullback@v1|XTIUSD@M15|2|+0.82|-|n<100|
|ema_pullback@v1|NAS100@M30|1|+0.45|-|n<100|
|ema_pullback@v1|NAS100@M15|4|-0.27|-1.93..+1.39|n<100|
|ema_pullback@v1|BTCUSD@M15|2|-1.03|-|n<100|
|ema_pullback@v1|BTCUSD@H1|1|-1.05|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|ema_pullback@v1|BE|1|+0.05|
|ema_pullback@v1|OFFLINE_SL|2|-1.05|
|ema_pullback@v1|SL|4|-1.02|
|ema_pullback@v1|TP|5|+1.54|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|ema_pullback@v1|12|+0.13|+0.06|+0.06|+1.33|+1.37|+1.37|

![equity](../charts/ema_pullback_equity.svg) ![hours](../charts/ema_pullback_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|ema_pullback@v1|XAUUSD@H1|1Y|106|+0.18|-0.02..+0.39|1.4|OPEN|
|ema_pullback@v1|XAUUSD@M30|1Y|143|+0.13|-0.05..+0.31|1.3|OPEN|
|ema_pullback@v1|BTCUSD@H1|1Y|234|+0.04|-0.09..+0.17|1.1|OPEN|
|ema_pullback@v1|XAUUSD@H1|3Y|356|+0.04|-0.06..+0.14|1.1|OPEN|
|ema_pullback@v1|NAS100@M30|1Y|163|+0.04|-0.13..+0.20|1.1|OPEN|
|ema_pullback@v1|XAUUSD@M30|3Y|482|+0.02|-0.07..+0.11|1.0|OPEN|
|ema_pullback@v1|NAS100@M30|3Y|539|0.00|-0.08..+0.09|1.0|OPEN|
|ema_pullback@v1|BTCUSD@H1|3Y|661|-0.01|-0.09..+0.06|1.0|OPEN|
|ema_pullback@v1|EURUSD@H1|3Y|375|-0.02|-0.12..+0.08|1.0|OPEN|
|ema_pullback@v1|NAS100@M15|3Y|785|-0.02|-0.10..+0.05|1.0|OPEN|
|ema_pullback@v1|NAS100@M15|1Y|259|-0.03|-0.16..+0.10|0.9|OPEN|
|ema_pullback@v1|BTCUSD@M30|1Y|347|-0.03|-0.14..+0.08|0.9|OPEN|
|ema_pullback@v1|XAUUSD@M15|1Y|233|-0.05|-0.19..+0.09|0.9|OPEN|
|ema_pullback@v1|XAUUSD@M15|3Y|717|-0.05|-0.13..+0.03|0.9|OPEN|
|ema_pullback@v1|EURUSD@H1|1Y|133|-0.07|-0.24..+0.11|0.9|OPEN|
|ema_pullback@v1|NAS100@H1|3Y|389|-0.07|-0.17..+0.02|0.9|OPEN|
|ema_pullback@v1|BTCUSD@M30|3Y|970|-0.08|-0.15..-0.02|0.9|AVOID|
|ema_pullback@v1|EURUSD@M30|1Y|164|-0.09|-0.25..+0.07|0.9|OPEN|
|ema_pullback@v1|XTIUSD@H1|1Y|133|-0.10|-0.25..+0.06|0.8|OPEN|
|ema_pullback@v1|NAS100@H1|1Y|116|-0.10|-0.27..+0.07|0.8|OPEN|
(+11 more → data/backtests.csv)
