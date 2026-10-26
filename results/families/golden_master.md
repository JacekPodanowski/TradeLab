# FAMILY golden_master | GENERAL | versions 5/10
[GENERAL] Works on: XAUUSD H1. Long only. v7 (MACD crossing up below zero in an EMA 200 uptrend, stop the 4-bar low, break-even at 1.5R, 4R target) and one change: no entry while the close is below the daily (D1) SMA 200.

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
|golden_master@v7|XAUUSD@H1|3Y|142|+0.45|+0.18..+0.72|1.8|FAV|
|golden_master@v8|XAUUSD@H1|3Y|138|+0.43|+0.13..+0.73|1.8|FAV|
|golden_master@v10|XAUUSD@H1|3Y|141|+0.43|+0.16..+0.70|1.8|FAV|
|golden_master@v6|XAUUSD@H1|3Y|87|+0.37|+0.07..+0.68|1.7|n<100|
|golden_master@v10|XAUUSD@H1|5Y|183|+0.36|+0.13..+0.59|1.6|FAV|
|golden_master@v4|XAUUSD@H1|3Y|142|+0.35|+0.11..+0.58|1.6|FAV|
|golden_master@v8|XAUUSD@H1|5Y|226|+0.34|+0.11..+0.58|1.6|FAV|
|golden_master@v7|XAUUSD@H1|5Y|230|+0.32|+0.11..+0.53|1.5|FAV|
|golden_master@v1|XAUUSD@H1|3Y|141|+0.31|+0.07..+0.54|1.5|FAV|
|golden_master@v5|XAUUSD@H1|3Y|142|+0.30|+0.08..+0.53|1.6|FAV|
|golden_master@v2|XAUUSD@H1|3Y|133|+0.27|+0.03..+0.52|1.4|FAV|
|golden_master@v2|XAUUSD@H1|5Y|195|+0.25|+0.05..+0.46|1.4|FAV|
|golden_master@v3|XAUUSD@H1|3Y|85|+0.24|-0.06..+0.53|1.4|n<100|
|golden_master@v6|XAUUSD@H1|5Y|155|+0.23|+0.01..+0.45|1.4|FAV|
|golden_master@v4|XAUUSD@H1|5Y|231|+0.22|+0.04..+0.40|1.4|FAV|
|golden_master@v1|XAUUSD@H1|5Y|228|+0.21|+0.03..+0.39|1.3|FAV|
|golden_master@v10|XAUUSD@H1|10Y|311|+0.18|+0.01..+0.35|1.3|FAV|
|golden_master@v5|XAUUSD@H1|5Y|232|+0.16|-0.01..+0.33|1.3|OPEN|
|golden_master@v3|XAUUSD@H1|5Y|144|+0.15|-0.08..+0.37|1.2|OPEN|
|golden_master@v8|XAUUSD@H1|10Y|430|+0.14|-0.02..+0.30|1.2|OPEN|
(+20 more → data/backtests.csv)
