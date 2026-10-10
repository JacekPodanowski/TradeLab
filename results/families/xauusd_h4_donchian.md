# FAMILY xauusd_h4_donchian | GENERAL | versions 3/10
[GENERAL] Works on: XAUUSD H4. v1's entry (long on an H4 close above the 20-bar high, close above the EMA 200) and 2 ATR stop; no 2R target: out at an H4 close below the lowest low of the previous 10 bars.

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
|xauusd_h4_donchian@v3|XAUUSD@H4|1Y|24|+0.89|+0.14..+1.65|3.9|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|1Y|39|+0.70|+0.31..+1.08|2.7|n<100|
|xauusd_h4_donchian@v2|XAUUSD@H4|1Y|25|+0.65|+0.13..+1.16|2.4|n<100|
|xauusd_h4_donchian@v3|XAUUSD@H4|3Y|72|+0.51|+0.08..+0.93|2.1|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|3Y|103|+0.51|+0.27..+0.75|2.0|FAV|
|xauusd_h4_donchian@v2|XAUUSD@H4|3Y|77|+0.41|+0.12..+0.69|1.8|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|5Y|156|+0.32|+0.12..+0.51|1.6|FAV|
|xauusd_h4_donchian@v2|XAUUSD@H4|5Y|116|+0.26|+0.03..+0.48|1.4|FAV|
|xauusd_h4_donchian@v3|XAUUSD@H4|5Y|118|+0.20|-0.09..+0.49|1.4|OPEN|
|xauusd_h4_donchian@v3|XAUUSD@H4|10Y|224|+0.15|-0.07..+0.37|1.3|OPEN|
|xauusd_h4_donchian@v1|XAUUSD@H4|10Y|291|+0.14|0.00..+0.28|1.2|FAV|
|xauusd_h4_donchian@v2|XAUUSD@H4|10Y|218|+0.12|-0.04..+0.28|1.2|OPEN|
