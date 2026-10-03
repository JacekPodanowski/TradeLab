# FAMILY rsi2_reversion | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, USDJPY, AUDUSD. Buy short-term oversold pullbacks (RSI2 < 10) when above the H1 200 EMA, sell overbought rallies when below. Exit when price closes back through the 5-period SMA. Flat before the 17:00 NY rollover (spread widening).

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|rsi2_reversion@v1|★|22|64|+0.01|-0.25..+0.26|1.0|-4.2|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|rsi2_reversion@v1|GBPUSD@M15|3|+0.52|-0.56..+1.61|n<100|
|rsi2_reversion@v1|EURUSD@H1|2|+0.38|+0.26..+0.50|n<100|
|rsi2_reversion@v1|USDJPY@M15|4|+0.21|-0.21..+0.63|n<100|
|rsi2_reversion@v1|EURUSD@M15|5|+0.14|-0.98..+1.26|n<100|
|rsi2_reversion@v1|GBPUSD@H1|1|+0.11|-|n<100|
|rsi2_reversion@v1|EURUSD@M30|2|-0.14|-|n<100|
|rsi2_reversion@v1|GBPUSD@M30|2|-0.22|-|n<100|
|rsi2_reversion@v1|USDJPY@H1|1|-1.04|-|n<100|
|rsi2_reversion@v1|USDJPY@M30|2|-1.05|-1.11..-0.99|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|rsi2_reversion@v1|SIGNAL|16|+0.40|
|rsi2_reversion@v1|SL|6|-1.05|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/rsi2_reversion_equity.svg) ![hours](../charts/rsi2_reversion_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|rsi2_reversion@v1|USDJPY@M30|1Y|332|-0.01|-0.07..+0.05|1.0|OPEN|
|rsi2_reversion@v1|GBPUSD@H1|3Y|528|-0.03|-0.08..+0.02|0.9|OPEN|
|rsi2_reversion@v1|USDJPY@M30|3Y|987|-0.03|-0.07..+0.01|0.9|OPEN|
|rsi2_reversion@v1|USDJPY@H1|3Y|498|-0.03|-0.08..+0.01|0.9|OPEN|
|rsi2_reversion@v1|EURUSD@M30|1Y|326|-0.04|-0.10..+0.02|0.9|OPEN|
|rsi2_reversion@v1|EURUSD@H1|3Y|545|-0.05|-0.10..0.00|0.8|OPEN|
|rsi2_reversion@v1|EURUSD@M30|3Y|1000|-0.05|-0.09..-0.01|0.8|AVOID|
|rsi2_reversion@v1|EURUSD@H1|1Y|167|-0.05|-0.13..+0.02|0.8|OPEN|
|rsi2_reversion@v1|USDJPY@M15|3Y|1724|-0.06|-0.08..-0.03|0.8|AVOID|
|rsi2_reversion@v1|USDJPY@M15|1Y|577|-0.07|-0.11..-0.02|0.7|AVOID|
|rsi2_reversion@v1|EURUSD@M15|1Y|577|-0.07|-0.11..-0.03|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@M30|3Y|1038|-0.07|-0.10..-0.03|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@M30|1Y|350|-0.07|-0.13..-0.01|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@H1|1Y|164|-0.07|-0.15..+0.01|0.8|OPEN|
|rsi2_reversion@v1|EURUSD@M15|3Y|1764|-0.07|-0.10..-0.04|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@M15|3Y|1727|-0.10|-0.12..-0.07|0.7|AVOID|
|rsi2_reversion@v1|USDJPY@H1|1Y|156|-0.10|-0.18..-0.02|0.6|AVOID|
|rsi2_reversion@v1|GBPUSD@M15|1Y|579|-0.10|-0.15..-0.06|0.7|AVOID|
