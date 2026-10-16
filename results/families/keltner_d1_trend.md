# FAMILY keltner_d1_trend | GENERAL | versions 3/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, GER40, US500, XAGUSD, ETHUSD, USDJPY H4 with D1 context. Long only. Buy the first H4 close above the daily (D1) Keltner band, 20 days and 2 ATR; the stop and the exit are the daily mid-line (a close below it), held up to 60 days. v3: v1 and one change, no 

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
|keltner_d1_trend@v2|XAGUSD@H4|3Y|18|+1.41|-0.53..+3.36|4.8|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|3Y|11|+1.10|-0.52..+2.72|4.6|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|3Y|15|+0.88|-0.26..+2.02|3.5|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|3Y|15|+0.84|-0.36..+2.05|3.5|n<100|
|keltner_d1_trend@v2|XAGUSD@H4|5Y|29|+0.82|-0.38..+2.03|3.1|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|5Y|16|+0.79|-0.29..+1.86|3.1|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|3Y|16|+0.78|-0.30..+1.85|3.1|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|5Y|16|+0.73|-0.41..+1.86|3.1|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|5Y|24|+0.69|-0.07..+1.46|2.7|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|10Y|45|+0.65|+0.12..+1.19|2.7|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|10Y|33|+0.59|-0.03..+1.22|2.6|n<100|
|keltner_d1_trend@v2|XAUUSD@H4|1Y|10|+0.49|-0.89..+1.87|1.9|n<100|
|keltner_d1_trend@v2|BTCUSD@H4|10Y|63|+0.48|-0.01..+0.98|1.9|n<100|
|keltner_d1_trend@v1|XAUUSD@H4|1Y|8|+0.46|-1.27..+2.20|1.9|n<100|
|keltner_d1_trend@v3|XAUUSD@H4|1Y|8|+0.46|-1.27..+2.20|1.9|n<100|
|keltner_d1_trend@v2|ETHUSD@H4|5Y|38|+0.45|-0.05..+0.94|2.0|n<100|
|keltner_d1_trend@v2|BTCUSD@H4|3Y|25|+0.40|-0.42..+1.21|1.8|n<100|
(+76 more → data/backtests.csv)
