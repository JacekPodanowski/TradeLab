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
|tsmom_12m@v2|XAGUSD@H4|1Y|11|+0.98|+0.30..+1.67|11.7|n<100|
|tsmom_12m@v1|XAUUSD@H4|1Y|11|+0.78|+0.13..+1.42|9.4|n<100|
|tsmom_12m@v2|XAUUSD@H4|1Y|11|+0.78|+0.13..+1.42|9.4|n<100|
|tsmom_12m@v1|XAUUSD@H4|3Y|34|+0.36|+0.03..+0.68|2.3|n<100|
|tsmom_12m@v2|XAUUSD@H4|3Y|34|+0.36|+0.03..+0.68|2.3|n<100|
|tsmom_12m@v2|BTCUSD@H4|3Y|35|+0.26|-0.12..+0.63|1.7|n<100|
|tsmom_12m@v1|USDJPY@H4|5Y|59|+0.25|+0.02..+0.48|1.8|n<100|
|tsmom_12m@v2|USDJPY@H4|5Y|59|+0.25|+0.02..+0.48|1.8|n<100|
|tsmom_12m@v1|NAS100@H4|1Y|11|+0.23|-0.25..+0.70|1.8|n<100|
|tsmom_12m@v2|NAS100@H4|1Y|11|+0.23|-0.25..+0.70|1.8|n<100|
|tsmom_12m@v2|XAGUSD@H4|3Y|34|+0.23|-0.11..+0.56|1.6|n<100|
|tsmom_12m@v1|GBPUSD@H4|1Y|11|+0.20|-0.31..+0.71|1.6|n<100|
|tsmom_12m@v2|GBPUSD@H4|1Y|11|+0.20|-0.31..+0.71|1.6|n<100|
|tsmom_12m@v1|XAUUSD@H4|5Y|57|+0.19|-0.04..+0.42|1.6|n<100|
|tsmom_12m@v2|XAUUSD@H4|5Y|57|+0.19|-0.04..+0.42|1.6|n<100|
|tsmom_12m@v2|AUDUSD@H4|1Y|11|+0.17|-0.45..+0.78|1.5|n<100|
|tsmom_12m@v1|XTIUSD@H4|3Y|34|+0.16|-0.07..+0.38|1.7|n<100|
|tsmom_12m@v2|XTIUSD@H4|3Y|34|+0.16|-0.07..+0.38|1.7|n<100|
|tsmom_12m@v1|XTIUSD@H4|5Y|57|+0.13|-0.05..+0.32|1.5|n<100|
|tsmom_12m@v2|XTIUSD@H4|5Y|57|+0.13|-0.05..+0.32|1.5|n<100|
(+56 more → data/backtests.csv)
