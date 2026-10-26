# FAMILY keltner_d1_trend | GENERAL | versions 4/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, GER40, US500, XAGUSD, ETHUSD, USDJPY H4 with D1 context. v3 (buy the first H4 close above the daily Keltner band, 20 days and 2 ATR, while the 12-month return is above 0; stop and exit the daily mid-line; up to 60 days) and one change: its mirror short, th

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
|keltner_d1_trend@v2|XAGUSD@H4|1Y|4|+6.85|-3.18..+16.87|46.6|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v4|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v2|XAGUSD@H4|3Y|18|+1.41|-0.53..+3.36|4.8|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|3Y|11|+1.10|-0.52..+2.72|4.6|n<100|
|keltner_d1_trend@v4|XAGUSD@H4|3Y|11|+1.10|-0.52..+2.72|4.6|n<100|
|keltner_d1_trend@v4|BTCUSD@H4|3Y|16|+0.99|-0.09..+2.08|4.0|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|3Y|15|+0.88|-0.26..+2.02|3.5|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|3Y|15|+0.84|-0.36..+2.05|3.5|n<100|
|keltner_d1_trend@v2|XAGUSD@H4|5Y|29|+0.82|-0.38..+2.03|3.1|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|5Y|16|+0.79|-0.29..+1.86|3.1|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|3Y|16|+0.78|-0.30..+1.85|3.1|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|5Y|16|+0.73|-0.41..+1.86|3.1|n<100|
|keltner_d1_trend@v4|BTCUSD@H4|1Y|5|+0.71|-0.75..+2.17|3.7|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|5Y|24|+0.69|-0.07..+1.46|2.7|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|10Y|45|+0.65|+0.12..+1.19|2.7|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|10Y|33|+0.59|-0.03..+1.22|2.6|n<100|
|keltner_d1_trend@v4|BTCUSD@H4|10Y|45|+0.56|+0.06..+1.06|2.5|n<100|
|keltner_d1_trend@v4|XAGUSD@H4|5Y|21|+0.56|-0.30..+1.43|2.7|n<100|
(+108 more → data/backtests.csv)
