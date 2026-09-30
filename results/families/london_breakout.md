# FAMILY london_breakout | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, XAUUSD. Break of the 00:00-07:00 London (Asian session) range during the first London hours. Stop at the middle of the range, fixed R target, flat by 16:00 London.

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
|london_breakout@v1|XAUUSD@M5|1Y|28|+0.04|-0.42..+0.51|1.1|n<100|
|london_breakout@v1|XAUUSD@M15|1Y|100|-0.04|-0.26..+0.18|0.9|OPEN|
|london_breakout@v1|GBPUSD@M5|3Y|272|-0.05|-0.19..+0.09|0.9|OPEN|
|london_breakout@v1|XAUUSD@M15|3Y|331|-0.08|-0.20..+0.04|0.9|OPEN|
|london_breakout@v1|GBPUSD@M15|3Y|358|-0.09|-0.21..+0.02|0.8|OPEN|
|london_breakout@v1|GBPUSD@M15|1Y|134|-0.10|-0.29..+0.10|0.8|OPEN|
|london_breakout@v1|EURUSD@M5|3Y|232|-0.12|-0.26..+0.03|0.8|OPEN|
|london_breakout@v1|EURUSD@M15|3Y|329|-0.13|-0.25..-0.01|0.8|AVOID|
|london_breakout@v1|XAUUSD@M5|3Y|138|-0.16|-0.35..+0.03|0.7|OPEN|
|london_breakout@v1|GBPUSD@M5|1Y|102|-0.17|-0.39..+0.05|0.7|OPEN|
|london_breakout@v1|EURUSD@M15|1Y|123|-0.21|-0.40..-0.01|0.7|AVOID|
|london_breakout@v1|EURUSD@M5|1Y|74|-0.22|-0.48..+0.03|0.6|n<100|
