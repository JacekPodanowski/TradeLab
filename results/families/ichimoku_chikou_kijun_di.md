# FAMILY ichimoku_chikou_kijun_di | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long when the Chikou span crosses above the Kijun line (close crosses the 26-bar Kijun read 26 bars back) while +DI is above -DI; short on the mirror. Entries only in the Frankfurt morning window. Stop = ATR; the source closes on the opposite signal and on an opposite DI 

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
|ichimoku_chikou_kijun_di@v1|XAUUSD@M30|3Y|157|+0.04|-0.27..+0.35|1.1|OPEN|
|ichimoku_chikou_kijun_di@v1|XAUUSD@M30|1Y|47|-0.06|-0.67..+0.55|0.9|n<100|
|ichimoku_chikou_kijun_di@v1|XAUUSD@M30|10Y|546|-0.06|-0.23..+0.11|0.9|OPEN|
|ichimoku_chikou_kijun_di@v1|XAUUSD@M30|5Y|278|-0.09|-0.31..+0.13|0.9|OPEN|
