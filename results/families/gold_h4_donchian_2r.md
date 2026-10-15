# FAMILY gold_h4_donchian_2r | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long-only Donchian breakout on gold H4. On each new H4 bar, if the just-closed bar closed above the highest high of the previous 20 bars and the bar before it did not, and the close is above the 200 EMA, buy at market. Stop 2 x ATR(20) below the fill, take profit at 2R (4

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
|gold_h4_donchian_2r@v1|XAUUSD@H4|1Y|57|+0.33|+0.13..+0.54|2.0|n<100|
|gold_h4_donchian_2r@v1|XAUUSD@H4|3Y|154|+0.26|+0.14..+0.39|1.7|FAV|
|gold_h4_donchian_2r@v1|XAUUSD@H4|5Y|226|+0.11|+0.01..+0.22|1.3|FAV|
|gold_h4_donchian_2r@v1|XAUUSD@H4|10Y|405|+0.07|-0.02..+0.15|1.1|OPEN|
