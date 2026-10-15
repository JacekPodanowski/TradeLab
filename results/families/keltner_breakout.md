# FAMILY keltner_breakout | GENERAL | versions 7/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, XTIUSD, GER40 H1 and H4. v6 (long on a close above the 2.5-ATR upper band, out below the mid-line, break-even at 1.5R) and one change: the mirror short below the lower band.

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
|keltner_breakout@v2|XTIUSD@H4|1Y|8|+1.20|-0.41..+2.81|6.7|n<100|
|keltner_breakout@v5|XTIUSD@H4|1Y|23|+0.99|-0.35..+2.32|3.0|n<100|
|keltner_breakout@v5|XAUUSD@H1|1Y|89|+0.83|+0.38..+1.29|2.8|n<100|
|keltner_breakout@v2|XAUUSD@H4|1Y|15|+0.71|+0.25..+1.16|8.0|n<100|
|keltner_breakout@v3|XAUUSD@H4|1Y|31|+0.71|+0.26..+1.16|3.9|n<100|
|keltner_breakout@v5|XAUUSD@H4|1Y|35|+0.67|+0.11..+1.23|3.0|n<100|
|keltner_breakout@v6|XAUUSD@H1|1Y|57|+0.65|+0.29..+1.02|3.3|n<100|
|keltner_breakout@v6|XTIUSD@H4|1Y|16|+0.65|-0.55..+1.85|2.5|n<100|
|keltner_breakout@v3|XTIUSD@H4|1Y|22|+0.64|-0.32..+1.60|2.6|n<100|
|keltner_breakout@v4|XTIUSD@H4|1Y|22|+0.64|-0.32..+1.60|2.5|n<100|
|keltner_breakout@v6|BTCUSD@H4|3Y|53|+0.59|+0.05..+1.12|2.1|n<100|
|keltner_breakout@v5|BTCUSD@H4|5Y|124|+0.58|+0.13..+1.04|2.0|FAV|
|keltner_breakout@v4|XAUUSD@H4|1Y|33|+0.56|+0.14..+0.98|3.4|n<100|
|keltner_breakout@v4|XAUUSD@H1|1Y|85|+0.53|+0.20..+0.87|2.4|n<100|
|keltner_breakout@v2|XAUUSD@H1|1Y|38|+0.53|+0.20..+0.86|3.6|n<100|
|keltner_breakout@v5|BTCUSD@H4|3Y|88|+0.52|-0.01..+1.06|1.9|n<100|
|keltner_breakout@v3|XAUUSD@H1|1Y|85|+0.52|+0.19..+0.85|2.3|n<100|
|keltner_breakout@v6|BTCUSD@H4|1Y|17|+0.51|-0.64..+1.66|1.8|n<100|
|keltner_breakout@v6|BTCUSD@H4|5Y|81|+0.50|+0.07..+0.93|1.9|n<100|
|keltner_breakout@v5|BTCUSD@H4|10Y|237|+0.50|+0.19..+0.80|1.8|FAV|
(+260 more → data/backtests.csv)
