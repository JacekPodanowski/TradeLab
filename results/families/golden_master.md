# FAMILY golden_master | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long only. In an EMA200 uptrend, buy when the MACD line crosses above its signal strictly below the zero line with the histogram expanding up. Stop at the lowest low of the last 4 bars, target 3R, move stop to break-even at 1.5R (50% of the target). Source: vidinozyer, "G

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
|golden_master@v1|XAUUSD@H1|3Y|141|+0.31|+0.07..+0.54|1.5|FAV|
|golden_master@v1|XAUUSD@H1|5Y|228|+0.21|+0.03..+0.39|1.3|FAV|
|golden_master@v1|XAUUSD@H1|10Y|429|+0.06|-0.07..+0.19|1.1|OPEN|
|golden_master@v1|XAUUSD@H1|1Y|44|+0.02|-0.37..+0.42|1.0|n<100|
