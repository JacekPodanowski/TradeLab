# FAMILY donchian_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XAUUSD, XTIUSD. Turtle-style breakout shortened to intraday: enter on a close beyond the previous 20-bar H1 channel, initial stop 2 ATR, trail 3 ATR behind price, no fixed target. Holds up to 48 hours.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|donchian_trend@v1|★|7|0|-0.96|-1.68..-0.24|0.0|-6.7|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|donchian_trend@v1|XAUUSD@M30|2|-0.79|-2.24..+0.66|n<100|
|donchian_trend@v1|XTIUSD@H1|1|-0.91|-|n<100|
|donchian_trend@v1|XAUUSD@H1|1|-1.01|-|n<100|
|donchian_trend@v1|BTCUSD@M30|1|-1.03|-|n<100|
|donchian_trend@v1|XTIUSD@M30|2|-1.10|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|donchian_trend@v1|OFFLINE_TRAIL|1|-0.56|
|donchian_trend@v1|SL|6|-1.03|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/donchian_trend_equity.svg) ![hours](../charts/donchian_trend_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|donchian_trend@v1|XAUUSD@M30|1Y|301|+0.08|-0.08..+0.25|1.2|OPEN|
|donchian_trend@v1|XAUUSD@H1|1Y|173|+0.05|-0.13..+0.24|1.1|OPEN|
|donchian_trend@v1|BTCUSD@M30|3Y|1071|+0.04|-0.06..+0.14|1.1|OPEN|
|donchian_trend@v1|XAUUSD@H1|3Y|506|+0.02|-0.08..+0.12|1.0|OPEN|
|donchian_trend@v1|BTCUSD@H1|3Y|619|+0.02|-0.10..+0.14|1.0|OPEN|
|donchian_trend@v1|BTCUSD@M30|1Y|406|+0.01|-0.14..+0.17|1.0|OPEN|
|donchian_trend@v1|BTCUSD@H1|10Y|1569|-0.02|-0.09..+0.06|1.0|OPEN|
|donchian_trend@v1|XTIUSD@H1|1Y|172|-0.03|-0.22..+0.16|1.0|OPEN|
|donchian_trend@v1|XAUUSD@M30|3Y|915|-0.04|-0.13..+0.05|0.9|OPEN|
|donchian_trend@v1|BTCUSD@H1|1Y|238|-0.10|-0.25..+0.05|0.8|OPEN|
|donchian_trend@v1|XTIUSD@H1|3Y|570|-0.12|-0.21..-0.03|0.8|AVOID|
|donchian_trend@v1|BTCUSD@M30|10Y|2764|-0.12|-0.18..-0.06|0.8|AVOID|
|donchian_trend@v1|XTIUSD@M30|1Y|310|-0.17|-0.32..-0.02|0.7|AVOID|
|donchian_trend@v1|XTIUSD@M30|3Y|1002|-0.21|-0.28..-0.13|0.7|AVOID|
