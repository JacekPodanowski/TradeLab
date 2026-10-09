# FAMILY xauusd_h4_donchian | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD H4. Long only. Buy when an H4 bar closes above the highest high of the previous 20 H4 bars and close > 200 EMA. Stop 2 x ATR(20) from fill, target 2R, one position. Source: https://www.mql5.com/en/code/77691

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
|xauusd_h4_donchian@v1|XAUUSD@H4|1Y|39|+0.69|+0.31..+1.08|2.7|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|3Y|103|+0.51|+0.27..+0.75|2.0|FAV|
|xauusd_h4_donchian@v1|XAUUSD@H4|5Y|156|+0.32|+0.12..+0.51|1.6|FAV|
|xauusd_h4_donchian@v1|XAUUSD@H4|10Y|291|+0.14|0.00..+0.28|1.2|FAV|
