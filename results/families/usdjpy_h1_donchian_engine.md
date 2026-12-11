# FAMILY usdjpy_h1_donchian_engine | GENERAL | versions 1/10
[GENERAL] Works on: USDJPY H1 only, long-only. Reopens the Donchian/Turtle continuation line with the exact FXEA365 "DONCHIAN ENGINE Free" settings: buy when the just-closed bar closes above the previous 40-bar Donchian upper channel; initial stop 2.0 x ATR(14); trail 8.0 x ATR(14); close after 60 b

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
|usdjpy_h1_donchian_engine@v1|USDJPY@H1|1Y|63|+0.44|0.00..+0.88|1.8|n<100|
|usdjpy_h1_donchian_engine@v1|USDJPY@H1|5Y|332|+0.43|+0.24..+0.63|1.7|FAV|
|usdjpy_h1_donchian_engine@v1|USDJPY@H1|3Y|197|+0.31|+0.07..+0.55|1.5|FAV|
|usdjpy_h1_donchian_engine@v1|USDJPY@H1|10Y|638|+0.29|+0.16..+0.43|1.5|FAV|
