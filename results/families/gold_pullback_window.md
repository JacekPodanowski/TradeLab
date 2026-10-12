# FAMILY gold_pullback_window | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD (source runs 5-minute gold, long-only path). Four-state entry: after an up close over an EMA basket (14/18/24), wait for a 1-3 candle pullback, then buy a close back above the high of the last $window bars. Stop 2.5 ATR, target 12 ATR, one position, at most 2 trades a day.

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
|gold_pullback_window@v1|XAUUSD@M5|1Y|440|+0.12|-0.06..+0.29|1.1|OPEN|
|gold_pullback_window@v1|XAUUSD@M5|3Y|1379|+0.07|-0.03..+0.17|1.1|OPEN|
|gold_pullback_window@v1|XAUUSD@M5|5Y|2335|-0.04|-0.11..+0.03|1.0|OPEN|
|gold_pullback_window@v1|XAUUSD@M5|10Y|4725|-0.13|-0.17..-0.08|0.9|AVOID|
