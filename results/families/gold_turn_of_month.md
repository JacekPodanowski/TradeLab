# FAMILY gold_turn_of_month | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Buy gold near the close of the last trading day of the month and exit about two trading days later (the second trading day of the next month). Seasonax turn-of-the-month event; the effect only exists from about 2006. Source: seasonax.com "How Does Gold Perform Around the 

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
|gold_turn_of_month@v1|XAUUSD@H1|1Y|14|+0.46|-0.11..+1.03|2.4|n<100|
|gold_turn_of_month@v1|XAUUSD@H1|3Y|45|+0.23|-0.06..+0.52|1.7|n<100|
|gold_turn_of_month@v1|XAUUSD@H1|5Y|75|+0.20|-0.01..+0.41|1.6|n<100|
|gold_turn_of_month@v1|XAUUSD@H1|10Y|150|+0.14|0.00..+0.28|1.4|OPEN|
