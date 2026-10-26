# FAMILY williams_r_trend_pullback | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, EURUSD, BTCUSD. Williams %R = 100*(close - highest(high,n)) / (highest(high,n) - lowest(low,n)); it runs 0 (top of the n-bar range) to -100 (bottom). Rule: while price is above its 200-period EMA, buy when %R crosses back up through -50 (trend pullback), and stand aside b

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
|williams_r_trend_pullback@v1|BTCUSD@H4|1Y|27|+0.45|-0.28..+1.19|1.9|n<100|
|williams_r_trend_pullback@v1|XAUUSD@H4|1Y|50|+0.38|+0.06..+0.69|2.0|n<100|
|williams_r_trend_pullback@v1|BTCUSD@H4|3Y|106|+0.14|-0.13..+0.42|1.3|OPEN|
|williams_r_trend_pullback@v1|XAUUSD@H4|3Y|144|+0.13|-0.05..+0.32|1.3|OPEN|
|williams_r_trend_pullback@v1|XAUUSD@H4|5Y|208|+0.09|-0.06..+0.24|1.2|OPEN|
|williams_r_trend_pullback@v1|BTCUSD@H4|5Y|151|+0.08|-0.14..+0.29|1.1|OPEN|
|williams_r_trend_pullback@v1|BTCUSD@H4|10Y|259|+0.06|-0.10..+0.21|1.1|OPEN|
|williams_r_trend_pullback@v1|XAUUSD@H4|10Y|381|+0.04|-0.07..+0.15|1.1|OPEN|
|williams_r_trend_pullback@v1|EURUSD@H4|1Y|49|-0.02|-0.34..+0.29|1.0|n<100|
|williams_r_trend_pullback@v1|EURUSD@H4|3Y|113|-0.05|-0.28..+0.18|0.9|OPEN|
|williams_r_trend_pullback@v1|EURUSD@H4|10Y|322|-0.06|-0.18..+0.06|0.9|OPEN|
|williams_r_trend_pullback@v1|EURUSD@H4|5Y|169|-0.09|-0.26..+0.07|0.8|OPEN|
