# FAMILY keltner_breakout | GENERAL | versions 4/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, XTIUSD, GER40 H1 and H4. Long only. v3 (a close above the upper Keltner band, out below its mid-line, a 1.5-ATR stop) and one change: the stop moves to the entry once a trade is 1.5R up.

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
|keltner_breakout@v2|XAUUSD@H4|1Y|15|+0.71|+0.25..+1.16|8.0|n<100|
|keltner_breakout@v3|XAUUSD@H4|1Y|31|+0.71|+0.26..+1.16|3.9|n<100|
|keltner_breakout@v3|XTIUSD@H4|1Y|22|+0.64|-0.32..+1.60|2.6|n<100|
|keltner_breakout@v4|XTIUSD@H4|1Y|22|+0.64|-0.32..+1.60|2.5|n<100|
|keltner_breakout@v4|XAUUSD@H4|1Y|33|+0.56|+0.14..+0.98|3.4|n<100|
|keltner_breakout@v4|XAUUSD@H1|1Y|85|+0.53|+0.20..+0.87|2.4|n<100|
|keltner_breakout@v2|XAUUSD@H1|1Y|38|+0.53|+0.20..+0.86|3.6|n<100|
|keltner_breakout@v3|XAUUSD@H1|1Y|85|+0.52|+0.19..+0.85|2.3|n<100|
|keltner_breakout@v3|XAUUSD@H4|3Y|93|+0.41|+0.14..+0.68|2.1|n<100|
|keltner_breakout@v4|BTCUSD@H4|5Y|117|+0.39|+0.04..+0.74|1.8|FAV|
|keltner_breakout@v1|XAUUSD@H4|1Y|31|+0.39|+0.10..+0.67|3.1|n<100|
|keltner_breakout@v4|XAUUSD@H4|3Y|95|+0.38|+0.12..+0.64|2.1|n<100|
|keltner_breakout@v3|BTCUSD@H4|5Y|117|+0.37|+0.02..+0.72|1.7|FAV|
|keltner_breakout@v4|BTCUSD@H4|3Y|82|+0.35|-0.07..+0.78|1.6|n<100|
|keltner_breakout@v4|BTCUSD@H4|10Y|222|+0.35|+0.11..+0.59|1.7|FAV|
|keltner_breakout@v1|XTIUSD@H4|1Y|22|+0.35|-0.25..+0.94|2.2|n<100|
|keltner_breakout@v3|BTCUSD@H4|10Y|221|+0.35|+0.10..+0.59|1.6|FAV|
|keltner_breakout@v3|BTCUSD@H4|3Y|82|+0.34|-0.09..+0.76|1.6|n<100|
|keltner_breakout@v4|GER40@H4|3Y|79|+0.30|+0.02..+0.59|1.7|n<100|
(+140 more → data/backtests.csv)
