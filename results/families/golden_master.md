# FAMILY golden_master | GENERAL | versions 3/10
[GENERAL] Works on: XAUUSD H1. Long only. v1 (MACD crossing up below zero in an EMA 200 uptrend, stop the 4-bar low, 3R) and one change: the source's break-even at 1.5R, which v1 wrote as breakeven: and so never ran. v5: v4 and one change, a 2-ATR trailing stop once a trade is 2R up (the 3R target s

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
|golden_master@v4|XAUUSD@H1|3Y|142|+0.35|+0.11..+0.58|1.6|FAV|
|golden_master@v1|XAUUSD@H1|3Y|141|+0.31|+0.07..+0.54|1.5|FAV|
|golden_master@v5|XAUUSD@H1|3Y|142|+0.30|+0.08..+0.53|1.6|FAV|
|golden_master@v2|XAUUSD@H1|3Y|133|+0.27|+0.03..+0.52|1.4|FAV|
|golden_master@v2|XAUUSD@H1|5Y|195|+0.25|+0.05..+0.46|1.4|FAV|
|golden_master@v3|XAUUSD@H1|3Y|85|+0.24|-0.06..+0.53|1.4|n<100|
|golden_master@v4|XAUUSD@H1|5Y|231|+0.22|+0.04..+0.40|1.4|FAV|
|golden_master@v1|XAUUSD@H1|5Y|228|+0.21|+0.03..+0.39|1.3|FAV|
|golden_master@v5|XAUUSD@H1|5Y|232|+0.16|-0.01..+0.33|1.3|OPEN|
|golden_master@v3|XAUUSD@H1|5Y|144|+0.15|-0.08..+0.37|1.2|OPEN|
|golden_master@v3|XAUUSD@H1|1Y|33|+0.13|-0.33..+0.59|1.2|n<100|
|golden_master@v2|XAUUSD@H1|10Y|369|+0.10|-0.04..+0.25|1.2|OPEN|
|golden_master@v4|XAUUSD@H1|1Y|44|+0.07|-0.32..+0.46|1.1|n<100|
|golden_master@v1|XAUUSD@H1|10Y|429|+0.06|-0.07..+0.19|1.1|OPEN|
|golden_master@v4|XAUUSD@H1|10Y|436|+0.06|-0.06..+0.19|1.1|OPEN|
|golden_master@v5|XAUUSD@H1|10Y|437|+0.03|-0.10..+0.15|1.0|OPEN|
|golden_master@v1|XAUUSD@H1|1Y|44|+0.02|-0.37..+0.42|1.0|n<100|
|golden_master@v2|XAUUSD@H1|1Y|44|+0.02|-0.37..+0.42|1.0|n<100|
|golden_master@v5|XAUUSD@H1|1Y|44|+0.02|-0.36..+0.40|1.0|n<100|
|golden_master@v3|XAUUSD@H1|10Y|286|-0.01|-0.16..+0.15|1.0|OPEN|
