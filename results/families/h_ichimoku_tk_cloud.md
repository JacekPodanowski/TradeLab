# FAMILY h_ichimoku_tk_cloud | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD. Classic Ichimoku Kinko Hyo. Long when Tenkan-sen crosses above Kijun-sen while price is above the Kumo (cloud); short on the mirror. Exit when price closes back through Kijun-sen. ATR stop is a catastrophic backstop only. Tenkan=donchian(9)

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
|h_ichimoku_tk_cloud@v1|XAUUSD@H4|1Y|22|+1.12|+0.22..+2.01|5.5|n<100|
|h_ichimoku_tk_cloud@v1|BTCUSD@H4|1Y|30|+0.29|-0.27..+0.85|1.6|n<100|
|h_ichimoku_tk_cloud@v1|USDJPY@H1|1Y|102|+0.27|+0.01..+0.52|1.7|FAV|
|h_ichimoku_tk_cloud@v1|USDJPY@H4|3Y|80|+0.24|-0.01..+0.50|1.6|n<100|
|h_ichimoku_tk_cloud@v1|EURUSD@H4|1Y|28|+0.23|-0.14..+0.61|1.7|n<100|
|h_ichimoku_tk_cloud@v1|BTCUSD@H4|5Y|153|+0.23|-0.04..+0.50|1.6|OPEN|
|h_ichimoku_tk_cloud@v1|BTCUSD@H4|10Y|239|+0.23|+0.02..+0.44|1.5|FAV|
|h_ichimoku_tk_cloud@v1|XAUUSD@H4|3Y|79|+0.21|-0.13..+0.54|1.4|n<100|
|h_ichimoku_tk_cloud@v1|XAUUSD@H1|1Y|110|+0.18|-0.02..+0.39|1.5|OPEN|
|h_ichimoku_tk_cloud@v1|BTCUSD@H4|3Y|97|+0.18|-0.09..+0.45|1.5|n<100|
|h_ichimoku_tk_cloud@v1|NAS100@H4|5Y|141|+0.18|-0.01..+0.36|1.4|OPEN|
|h_ichimoku_tk_cloud@v1|USDJPY@H1|5Y|561|+0.17|+0.04..+0.30|1.4|FAV|
|h_ichimoku_tk_cloud@v1|USDJPY@H4|5Y|147|+0.15|-0.06..+0.37|1.3|OPEN|
|h_ichimoku_tk_cloud@v1|XAUUSD@H4|5Y|145|+0.14|-0.09..+0.38|1.3|OPEN|
|h_ichimoku_tk_cloud@v1|NAS100@H4|3Y|81|+0.14|-0.12..+0.40|1.3|n<100|
|h_ichimoku_tk_cloud@v1|EURUSD@H4|3Y|89|+0.14|-0.09..+0.37|1.3|n<100|
|h_ichimoku_tk_cloud@v1|USDJPY@H4|10Y|281|+0.13|-0.01..+0.28|1.3|OPEN|
|h_ichimoku_tk_cloud@v1|USDJPY@H1|3Y|331|+0.12|-0.05..+0.29|1.3|OPEN|
|h_ichimoku_tk_cloud@v1|USDJPY@H1|10Y|1131|+0.08|0.00..+0.17|1.2|FAV|
|h_ichimoku_tk_cloud@v1|XAUUSD@H4|10Y|284|+0.08|-0.07..+0.23|1.2|OPEN|
(+20 more → data/backtests.csv)
