# FAMILY fx_post_fix_drift | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD. Krohn, Mueller & Whelan (2024), Foreign exchange fixings and returns around the clock, Journal of Finance 79(1): the dollar rises into the fixes and falls after them, t 4.5-11.7 over 1999-2019, ~2 bps a leg, most windows negative at full spread. One leg only (the 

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
|fx_post_fix_drift@v1|GBPUSD@M15|3Y|768|-0.02|-0.06..+0.02|0.9|OPEN|
|fx_post_fix_drift@v1|EURUSD@M15|3Y|768|-0.03|-0.07..+0.01|0.9|OPEN|
|fx_post_fix_drift@v1|GBPUSD@M15|1Y|257|-0.05|-0.12..+0.01|0.8|OPEN|
|fx_post_fix_drift@v1|EURUSD@M15|1Y|258|-0.07|-0.14..0.00|0.8|AVOID|
