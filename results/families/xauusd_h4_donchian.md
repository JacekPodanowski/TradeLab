# FAMILY xauusd_h4_donchian | GENERAL | versions 2/10
[GENERAL] Works on: XAUUSD H4. Long only. v1 (an H4 close above the 20-bar high above the EMA 200, a 2-ATR stop, 2R) and one change: no entry while golds 12-month (252 daily bars) return is negative. v7: v6 and one change: the 12-month gate asks a return above 10%, not above 0. v8: v7 and one change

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
|xauusd_h4_donchian@v4|XAUUSD@H4|1Y|39|+0.70|+0.31..+1.08|2.7|n<100|
|xauusd_h4_donchian@v6|XAUUSD@H4|1Y|39|+0.70|+0.31..+1.08|2.7|n<100|
|xauusd_h4_donchian@v7|XAUUSD@H4|1Y|39|+0.70|+0.31..+1.08|2.7|n<100|
|xauusd_h4_donchian@v2|XAUUSD@H4|1Y|25|+0.65|+0.13..+1.16|2.4|n<100|
|xauusd_h4_donchian@v8|XAUUSD@H4|1Y|46|+0.63|+0.34..+0.92|2.9|n<100|
|xauusd_h4_donchian@v5|XAUUSD@H4|1Y|40|+0.58|+0.23..+0.94|2.8|n<100|
|xauusd_h4_donchian@v7|XAUUSD@H4|3Y|95|+0.58|+0.33..+0.83|2.2|n<100|
|xauusd_h4_donchian@v7|XAUUSD@H4|5Y|100|+0.53|+0.28..+0.77|2.1|FAV|
|xauusd_h4_donchian@v3|XAUUSD@H4|3Y|72|+0.51|+0.08..+0.93|2.1|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|3Y|103|+0.51|+0.27..+0.75|2.0|FAV|
|xauusd_h4_donchian@v4|XAUUSD@H4|3Y|103|+0.51|+0.27..+0.75|2.0|FAV|
|xauusd_h4_donchian@v6|XAUUSD@H4|3Y|103|+0.51|+0.27..+0.75|2.0|FAV|
|xauusd_h4_donchian@v8|XAUUSD@H4|3Y|112|+0.51|+0.32..+0.70|2.3|FAV|
|xauusd_h4_donchian@v8|XAUUSD@H4|5Y|117|+0.51|+0.32..+0.69|2.3|FAV|
|xauusd_h4_donchian@v5|XAUUSD@H4|3Y|105|+0.50|+0.29..+0.72|2.4|FAV|
|xauusd_h4_donchian@v2|XAUUSD@H4|3Y|77|+0.41|+0.12..+0.69|1.8|n<100|
|xauusd_h4_donchian@v6|XAUUSD@H4|5Y|131|+0.40|+0.19..+0.61|1.8|FAV|
|xauusd_h4_donchian@v8|XAUUSD@H4|10Y|189|+0.34|+0.20..+0.49|1.8|FAV|
(+12 more → data/backtests.csv)
