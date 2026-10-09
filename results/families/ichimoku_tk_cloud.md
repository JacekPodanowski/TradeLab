# FAMILY ichimoku_tk_cloud | GENERAL | versions 1/10
[GENERAL] Tenkan/Kijun = Donchian(9)/(26) midpoints; cloud = 26-bar-lagged max/min of (tenkan+kijun)/2 and Donchian(52); TK cross beyond the cloud with the D1 SMA(200). Sources: Deng et al. 2021 IJFE (OOS fails on FX); Liberated Stock Trader 15,024 trades.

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
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.07|+0.19..+1.96|2.3|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H4|1Y|16|+0.97|+0.03..+1.91|4.0|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|1Y|46|+0.74|-0.05..+1.54|2.0|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|3Y|249|+0.64|+0.17..+1.11|1.7|FAV|
|ichimoku_tk_cloud@v1|XAUUSD@H4|3Y|51|+0.42|-0.02..+0.86|1.8|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|3Y|145|+0.31|-0.08..+0.70|1.4|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H4|3Y|56|+0.28|-0.11..+0.68|1.5|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H4|10Y|160|+0.25|+0.01..+0.48|1.4|FAV|
|ichimoku_tk_cloud@v1|NAS100@H1|3Y|177|+0.24|-0.10..+0.59|1.3|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H4|5Y|82|+0.22|-0.08..+0.52|1.4|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|5Y|435|+0.21|-0.08..+0.51|1.2|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H4|10Y|185|+0.20|0.00..+0.39|1.3|FAV|
|ichimoku_tk_cloud@v1|XAUUSD@H4|5Y|93|+0.18|-0.14..+0.50|1.3|n<100|
|ichimoku_tk_cloud@v1|NAS100@H1|5Y|238|+0.15|-0.14..+0.43|1.2|OPEN|
|ichimoku_tk_cloud@v1|NAS100@M30|5Y|345|+0.13|-0.14..+0.40|1.2|OPEN|
|ichimoku_tk_cloud@v1|NAS100@M30|3Y|256|+0.12|-0.20..+0.44|1.1|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@H1|5Y|261|+0.10|-0.18..+0.37|1.1|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@H1|10Y|486|+0.09|-0.13..+0.31|1.1|OPEN|
|ichimoku_tk_cloud@v1|NAS100@H1|10Y|541|+0.08|-0.09..+0.25|1.1|OPEN|
|ichimoku_tk_cloud@v1|XAUUSD@M30|10Y|799|+0.02|-0.17..+0.21|1.0|OPEN|
(+16 more → data/backtests.csv)
