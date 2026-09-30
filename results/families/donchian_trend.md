# FAMILY donchian_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XAUUSD, XTIUSD. Turtle-style breakout shortened to intraday: enter on a close beyond the previous 20-bar H1 channel, initial stop 2 ATR, trail 3 ATR behind price, no fixed target. Holds up to 48 hours.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|donchian_trend@v1|★|4|0|-1.06|-|0.0|-4.3|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|donchian_trend@v1|XAUUSD@H1|1|-1.01|-|n<100|
|donchian_trend@v1|XAUUSD@M30|1|-1.02|-|n<100|
|donchian_trend@v1|BTCUSD@M30|1|-1.03|-|n<100|
|donchian_trend@v1|XTIUSD@M30|1|-1.20|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|donchian_trend@v1|SL|4|-1.06|

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/donchian_trend_equity.svg) ![hours](../charts/donchian_trend_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|donchian_trend@v1|BTCUSD@H1|5Y|974|+0.08|-0.03..+0.20|1.2|OPEN|
|donchian_trend@v1|BTCUSD@H1|3Y|615|+0.06|-0.08..+0.21|1.1|OPEN|
|donchian_trend@v1|BTCUSD@M30|3Y|1063|+0.06|-0.06..+0.18|1.1|OPEN|
|donchian_trend@v1|XAUUSD@H1|1Y|167|+0.06|-0.16..+0.27|1.1|OPEN|
|donchian_trend@v1|BTCUSD@M30|5Y|1671|+0.05|-0.04..+0.14|1.1|OPEN|
|donchian_trend@v1|XAUUSD@H1|3Y|508|+0.05|-0.08..+0.17|1.1|OPEN|
|donchian_trend@v1|XAUUSD@M30|1Y|299|+0.04|-0.14..+0.22|1.1|OPEN|
|donchian_trend@v1|BTCUSD@M30|1Y|409|+0.02|-0.16..+0.20|1.0|OPEN|
|donchian_trend@v1|XAUUSD@H1|5Y|872|-0.02|-0.11..+0.07|1.0|OPEN|
|donchian_trend@v1|XAUUSD@M30|3Y|919|-0.02|-0.13..+0.09|1.0|OPEN|
|donchian_trend@v1|BTCUSD@H1|1Y|238|-0.03|-0.21..+0.15|0.9|OPEN|
|donchian_trend@v1|XAUUSD@H1|10Y|1744|-0.05|-0.12..+0.01|0.9|OPEN|
|donchian_trend@v1|XTIUSD@H1|1Y|172|-0.06|-0.29..+0.16|0.9|OPEN|
|donchian_trend@v1|XTIUSD@H1|3Y|569|-0.11|-0.22..0.00|0.8|AVOID|
|donchian_trend@v1|XTIUSD@M30|3Y|1010|-0.20|-0.29..-0.11|0.7|AVOID|
|donchian_trend@v1|XTIUSD@M30|1Y|321|-0.23|-0.39..-0.07|0.6|AVOID|
