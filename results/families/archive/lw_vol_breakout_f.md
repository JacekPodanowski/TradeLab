# FAMILY lw_vol_breakout_f | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. From formation lw_vol_breakout, the Lab's recipe for a formation whose interval is above 0 but not yet confirmed (formations/to_strategy.py).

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
|lw_vol_breakout_f@v1|XAUUSD@H1|1Y|247|+0.07|-0.11..+0.25|1.1|OPEN|
|lw_vol_breakout_f@v1|XAUUSD@H1|3Y|732|+0.02|-0.08..+0.13|1.0|OPEN|
|lw_vol_breakout_f@v1|XAUUSD@H1|10Y|2350|0.00|-0.06..+0.05|1.0|OPEN|
|lw_vol_breakout_f@v1|XAUUSD@H1|5Y|1210|-0.03|-0.11..+0.05|1.0|OPEN|
