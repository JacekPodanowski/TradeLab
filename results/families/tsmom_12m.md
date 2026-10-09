# FAMILY tsmom_12m | GENERAL | versions 2/10
[GENERAL] Works on: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, XAGUSD, AUDUSD, USDCAD, ETHUSD. On the last trading day of each month, go long when the close is above the close 12 months (252 trading days) earlier, short when below; hold about four weeks, a 3-ATR daily stop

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
|tsmom_12m@v2|XAGUSD@H4|1Y|11|+0.95|+0.28..+1.63|11.4|n<100|
|tsmom_12m@v1|XAUUSD@H4|1Y|11|+0.77|+0.13..+1.41|9.4|n<100|
|tsmom_12m@v2|XAUUSD@H4|1Y|11|+0.77|+0.13..+1.41|9.4|n<100|
|tsmom_12m@v1|XAUUSD@H4|3Y|34|+0.35|+0.02..+0.68|2.3|n<100|
|tsmom_12m@v2|XAUUSD@H4|3Y|34|+0.35|+0.02..+0.68|2.3|n<100|
|tsmom_12m@v2|BTCUSD@H4|3Y|35|+0.26|-0.11..+0.63|1.7|n<100|
|tsmom_12m@v1|USDJPY@H4|5Y|59|+0.25|+0.02..+0.48|1.8|n<100|
|tsmom_12m@v2|USDJPY@H4|5Y|59|+0.25|+0.02..+0.48|1.8|n<100|
|tsmom_12m@v1|NAS100@H4|1Y|11|+0.23|-0.25..+0.70|1.8|n<100|
|tsmom_12m@v2|NAS100@H4|1Y|11|+0.23|-0.25..+0.70|1.8|n<100|
|tsmom_12m@v2|XAGUSD@H4|3Y|34|+0.20|-0.13..+0.53|1.6|n<100|
|tsmom_12m@v1|GBPUSD@H4|1Y|11|+0.20|-0.31..+0.70|1.6|n<100|
|tsmom_12m@v2|GBPUSD@H4|1Y|11|+0.20|-0.31..+0.70|1.6|n<100|
|tsmom_12m@v1|XAUUSD@H4|5Y|57|+0.19|-0.05..+0.42|1.6|n<100|
|tsmom_12m@v2|XAUUSD@H4|5Y|57|+0.19|-0.05..+0.42|1.6|n<100|
|tsmom_12m@v2|AUDUSD@H4|1Y|11|+0.16|-0.45..+0.78|1.5|n<100|
|tsmom_12m@v1|XTIUSD@H4|3Y|34|+0.16|-0.06..+0.39|1.7|n<100|
|tsmom_12m@v2|XTIUSD@H4|3Y|34|+0.16|-0.06..+0.39|1.7|n<100|
|tsmom_12m@v1|XTIUSD@H4|5Y|57|+0.14|-0.05..+0.32|1.5|n<100|
|tsmom_12m@v2|XTIUSD@H4|5Y|57|+0.14|-0.05..+0.32|1.5|n<100|
(+56 more → data/backtests.csv)
