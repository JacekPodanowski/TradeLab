# FAMILY xauusd_d1_regime_pullback | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long-only gold pullback inside a daily uptrend. Enter while price is above the D1 SMA(200), the D1 RSI(14) is below 50, and price is at or below the D1 SMA(10) x 1.05 (not extended). Exit when price closes back below the D1 SMA(50), the D1 RSI(14) exceeds 75, or a 3xATR(1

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
|xauusd_d1_regime_pullback@v1|XAUUSD@H4|1Y|41|+0.11|0.00..+0.21|5.4|n<100|
|xauusd_d1_regime_pullback@v1|XAUUSD@H4|3Y|185|+0.05|+0.01..+0.08|2.8|FAV|
|xauusd_d1_regime_pullback@v1|XAUUSD@H4|5Y|242|+0.04|+0.01..+0.08|2.3|FAV|
|xauusd_d1_regime_pullback@v1|XAUUSD@H4|10Y|526|+0.01|-0.01..+0.02|1.2|OPEN|
