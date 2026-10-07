# FAMILY xauusd_asia_drift | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Gold's return comes mostly in Asian hours, US hours are flat or negative (SSRN 7257240, hourly 2024-2026: Asia 77% of the log return; Blose et al. on COMEX 1985-2012: overnight positive, day negative; evtradelabs M1 2003-2026: Asia +0.029% a session, p<0.001, said to be b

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
|xauusd_asia_drift@v1|XAUUSD@M15|1Y|256|+0.10|-0.03..+0.23|1.2|OPEN|
|xauusd_asia_drift@v1|XAUUSD@M15|3Y|771|+0.03|-0.04..+0.10|1.1|OPEN|
|xauusd_asia_drift@v1|XAUUSD@M15|5Y|1286|-0.01|-0.06..+0.05|1.0|OPEN|
|xauusd_asia_drift@v1|XAUUSD@M15|10Y|2576|-0.06|-0.09..-0.02|0.9|AVOID|
