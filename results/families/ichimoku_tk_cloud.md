# FAMILY ichimoku_tk_cloud | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, US500. Tenkan/Kijun = Donchian(9)/(26) midpoints; cloud = 26-bar-lagged max/min of (tenkan+kijun)/2 and Donchian(52); TK cross beyond the cloud with the D1 SMA(200). Sources: Deng et al. 2021 IJFE (OOS fails on FX); Liberated Stock Trader 15,024 trades.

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
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.08|+0.20..+1.97|2.3|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H4|1Y|16|+0.97|+0.04..+1.91|4.0|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|1Y|46|+0.75|-0.05..+1.55|2.1|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|3Y|249|+0.66|+0.18..+1.13|1.8|FAV|
|ichimoku_tk_cloud@v1|XAUUSD@H4|3Y|51|+0.42|-0.02..+0.86|1.8|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|3Y|145|+0.32|-0.07..+0.71|1.4|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H4|3Y|56|+0.27|-0.12..+0.66|1.5|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H4|10Y|160|+0.25|+0.01..+0.48|1.4|FAV|
|ichimoku_tk_cloud@v1|XAUUSD@M30|5Y|435|+0.22|-0.07..+0.52|1.2|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H4|5Y|82|+0.21|-0.09..+0.50|1.4|n<100|
|ichimoku_tk_cloud@v1|NAS100@H1|3Y|177|+0.20|-0.13..+0.53|1.3|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@H4|5Y|93|+0.18|-0.14..+0.51|1.3|n<100|
|ichimoku_tk_cloud@v1|NAS100@H4|10Y|185|+0.17|-0.02..+0.36|1.3|OPEN|
|ichimoku_tk_cloud@v1|NAS100@M30|5Y|345|+0.11|-0.15..+0.38|1.1|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H1|5Y|238|+0.11|-0.16..+0.39|1.1|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@H1|5Y|261|+0.10|-0.17..+0.38|1.1|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@H1|10Y|486|+0.10|-0.12..+0.32|1.1|OPEN|
|ichimoku_tk_cloud@v1|NAS100@M30|3Y|256|+0.10|-0.21..+0.41|1.1|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H1|10Y|541|+0.03|-0.13..+0.20|1.0|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@M30|10Y|800|+0.03|-0.16..+0.23|1.0|OPEN|
(+16 more → data/backtests.csv)
