# FAMILY rsi2_reversion | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, USDJPY, AUDUSD. Buy short-term oversold pullbacks (RSI2 < 10) when above the H1 200 EMA, sell overbought rallies when below. Exit when price closes back through the 5-period SMA. Flat before the 17:00 NY rollover (spread widening).

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|rsi2_reversion@v1|★|6|67|+0.29|-|4.2|-0.5|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|rsi2_reversion@v1|EURUSD@M15|2|+0.64|-|n<100|
|rsi2_reversion@v1|EURUSD@H1|1|+0.36|-|n<100|
|rsi2_reversion@v1|USDJPY@M15|2|+0.07|-|n<100|
|rsi2_reversion@v1|GBPUSD@M15|1|-0.04|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|rsi2_reversion@v1|SIGNAL|6|+0.29|

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/rsi2_reversion_equity.svg) ![hours](../charts/rsi2_reversion_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|rsi2_reversion@v1|GBPUSD@H1|3Y|530|-0.03|-0.09..+0.03|0.9|OPEN|
|rsi2_reversion@v1|USDJPY@M30|1Y|337|-0.03|-0.10..+0.04|0.9|OPEN|
|rsi2_reversion@v1|USDJPY@M30|3Y|999|-0.03|-0.08..+0.01|0.9|OPEN|
|rsi2_reversion@v1|EURUSD@M30|1Y|336|-0.04|-0.11..+0.04|0.9|OPEN|
|rsi2_reversion@v1|USDJPY@H1|3Y|505|-0.04|-0.09..+0.02|0.9|OPEN|
|rsi2_reversion@v1|EURUSD@H1|3Y|554|-0.04|-0.10..+0.02|0.9|OPEN|
|rsi2_reversion@v1|EURUSD@H1|1Y|172|-0.04|-0.14..+0.05|0.8|OPEN|
|rsi2_reversion@v1|EURUSD@M30|3Y|1007|-0.05|-0.09..-0.01|0.8|AVOID|
|rsi2_reversion@v1|USDJPY@M15|3Y|1728|-0.06|-0.09..-0.03|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@H1|1Y|158|-0.07|-0.17..+0.02|0.7|OPEN|
|rsi2_reversion@v1|EURUSD@M15|3Y|1767|-0.07|-0.11..-0.04|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@M30|3Y|1037|-0.07|-0.12..-0.03|0.8|AVOID|
|rsi2_reversion@v1|GBPUSD@M30|1Y|340|-0.09|-0.15..-0.02|0.7|AVOID|
|rsi2_reversion@v1|EURUSD@M15|1Y|584|-0.09|-0.14..-0.04|0.7|AVOID|
|rsi2_reversion@v1|USDJPY@M15|1Y|579|-0.09|-0.14..-0.04|0.7|AVOID|
|rsi2_reversion@v1|GBPUSD@M15|3Y|1721|-0.09|-0.12..-0.06|0.7|AVOID|
|rsi2_reversion@v1|USDJPY@H1|1Y|156|-0.10|-0.19..-0.01|0.6|AVOID|
|rsi2_reversion@v1|GBPUSD@M15|1Y|567|-0.11|-0.16..-0.06|0.6|AVOID|
