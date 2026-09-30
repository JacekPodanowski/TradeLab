# FAMILY ema_pullback | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, BTCUSD, EURUSD, XTIUSD. In an established trend (EMA20 > EMA50, price on the right side of the H1 200 EMA, ADX > 20), enter when a pullback touches EMA20 and the bar closes back in trend direction. Stop beyond the pullback swing, 2R target, break-even at 1R. May h

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|ema_pullback@v1|XAUUSD@M30|1Y|141|+0.20|-0.01..+0.41|1.4|OPEN|
|ema_pullback@v1|XAUUSD@H1|1Y|99|+0.19|-0.05..+0.43|1.4|n<100|
|ema_pullback@v1|NAS100@M30|1Y|165|+0.07|-0.13..+0.27|1.1|OPEN|
|ema_pullback@v1|BTCUSD@H1|1Y|236|+0.06|-0.09..+0.21|1.1|OPEN|
|ema_pullback@v1|XAUUSD@M30|3Y|485|+0.04|-0.07..+0.15|1.1|OPEN|
|ema_pullback@v1|XAUUSD@H1|3Y|352|+0.03|-0.09..+0.15|1.1|OPEN|
|ema_pullback@v1|NAS100@M15|1Y|254|+0.02|-0.14..+0.17|1.0|OPEN|
|ema_pullback@v1|EURUSD@H1|1Y|132|+0.01|-0.20..+0.22|1.0|OPEN|
|ema_pullback@v1|BTCUSD@H1|3Y|658|0.00|-0.08..+0.09|1.0|OPEN|
|ema_pullback@v1|EURUSD@H1|3Y|378|0.00|-0.12..+0.11|1.0|OPEN|
|ema_pullback@v1|XAUUSD@M15|1Y|227|0.00|-0.17..+0.17|1.0|OPEN|
|ema_pullback@v1|NAS100@M30|3Y|541|-0.01|-0.12..+0.09|1.0|OPEN|
|ema_pullback@v1|XAUUSD@H1|5Y|586|-0.02|-0.12..+0.07|1.0|OPEN|
|ema_pullback@v1|NAS100@M15|3Y|780|-0.02|-0.11..+0.07|1.0|OPEN|
|ema_pullback@v1|XAUUSD@M15|3Y|716|-0.02|-0.12..+0.07|1.0|OPEN|
|ema_pullback@v1|BTCUSD@M30|1Y|338|-0.02|-0.16..+0.11|1.0|OPEN|
|ema_pullback@v1|XAUUSD@M30|5Y|827|-0.03|-0.11..+0.05|0.9|OPEN|
|ema_pullback@v1|BTCUSD@H1|5Y|991|-0.03|-0.11..+0.04|0.9|OPEN|
|ema_pullback@v1|NAS100@H1|3Y|390|-0.05|-0.16..+0.07|0.9|OPEN|
|ema_pullback@v1|NAS100@H1|1Y|118|-0.05|-0.25..+0.16|0.9|OPEN|
(+15 more → data/backtests.csv)
