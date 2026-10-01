# FAMILY london_breakout | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, XAUUSD. Break of the 00:00-07:00 London (Asian session) range during the first London hours. Stop at the middle of the range, fixed R target, flat by 16:00 London.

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
|london_breakout@v1|XAUUSD@M5|1Y|23|+0.06|-0.37..+0.49|1.1|n<100|
|london_breakout@v1|XAUUSD@M15|1Y|91|-0.02|-0.20..+0.17|1.0|n<100|
|london_breakout@v1|XAUUSD@M15|3Y|322|-0.07|-0.17..+0.03|0.9|OPEN|
|london_breakout@v1|GBPUSD@M5|3Y|272|-0.09|-0.21..+0.02|0.8|OPEN|
|london_breakout@v1|GBPUSD@M15|3Y|357|-0.10|-0.20..0.00|0.8|OPEN|
|london_breakout@v1|EURUSD@M5|3Y|232|-0.13|-0.25..0.00|0.8|AVOID|
|london_breakout@v1|EURUSD@M15|3Y|335|-0.13|-0.23..-0.03|0.8|AVOID|
|london_breakout@v1|XAUUSD@M5|3Y|129|-0.13|-0.30..+0.03|0.8|OPEN|
|london_breakout@v1|GBPUSD@M15|1Y|136|-0.14|-0.30..+0.02|0.8|OPEN|
|london_breakout@v1|EURUSD@M15|1Y|126|-0.21|-0.37..-0.05|0.7|AVOID|
|london_breakout@v1|GBPUSD@M5|1Y|103|-0.22|-0.41..-0.04|0.7|AVOID|
|london_breakout@v1|EURUSD@M5|1Y|72|-0.29|-0.49..-0.08|0.6|n<100|
