# FAMILY turtle_fixed_bracket | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, XAGUSD. Donchian breakout: enter on a close beyond the previous 20-bar channel, place a fixed bracket at the fill - stop 2 x ATR, target 6 x ATR - and leave it alone (no trailing, no break-even). Source: PrimeFold Press ('The Exit Rule That Survived' / 'The Turtle System 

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
|turtle_fixed_bracket@v1|XAGUSD@H4|1Y|47|+0.45|0.00..+0.90|1.8|n<100|
|turtle_fixed_bracket@v1|XAUUSD@H4|1Y|49|+0.14|-0.29..+0.57|1.2|n<100|
|turtle_fixed_bracket@v1|XAUUSD@H4|3Y|136|+0.13|-0.13..+0.38|1.2|OPEN|
|turtle_fixed_bracket@v1|XAUUSD@H4|5Y|215|+0.11|-0.09..+0.31|1.1|OPEN|
|turtle_fixed_bracket@v1|XAUUSD@H4|10Y|427|+0.04|-0.10..+0.18|1.1|OPEN|
|turtle_fixed_bracket@v1|XAGUSD@H4|3Y|144|-0.04|-0.27..+0.19|1.0|OPEN|
|turtle_fixed_bracket@v1|XAGUSD@H4|5Y|218|-0.05|-0.24..+0.14|0.9|OPEN|
|turtle_fixed_bracket@v1|XAGUSD@H4|10Y|464|-0.18|-0.30..-0.06|0.8|AVOID|
