# FAMILY keltner_d1_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, GER40, US500, XAGUSD, ETHUSD, USDJPY H4 with D1 context. Long only. Buy the first H4 close above the daily (D1) Keltner band, 20 days and 2 ATR; the stop and the exit are the daily mid-line (a close below it), held up to 60 days.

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
|keltner_d1_trend@v1|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|3Y|15|+0.84|-0.36..+2.05|3.5|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|3Y|16|+0.78|-0.30..+1.85|3.1|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|5Y|24|+0.69|-0.07..+1.46|2.7|n<100|
|keltner_d1_trend@v1|BTCUSD@H4|10Y|45|+0.65|+0.12..+1.19|2.7|n<100|
|keltner_d1_trend@v1|XAUUSD@H4|1Y|8|+0.46|-1.27..+2.20|1.9|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|5Y|24|+0.38|-0.39..+1.14|2.0|n<100|
|keltner_d1_trend@v1|XAUUSD@H4|5Y|26|+0.37|-0.22..+0.95|1.9|n<100|
|keltner_d1_trend@v1|ETHUSD@H4|5Y|28|+0.32|-0.14..+0.79|1.9|n<100|
|keltner_d1_trend@v1|ETHUSD@H4|3Y|17|+0.32|-0.40..+1.04|1.7|n<100|
|keltner_d1_trend@v1|US500@H4|3Y|13|+0.31|-0.28..+0.91|2.2|n<100|
|keltner_d1_trend@v1|XAUUSD@H4|3Y|21|+0.22|-0.48..+0.92|1.5|n<100|
|keltner_d1_trend@v1|XAUUSD@H4|10Y|49|+0.20|-0.17..+0.57|1.5|n<100|
|keltner_d1_trend@v1|NAS100@H4|3Y|15|+0.19|-0.34..+0.73|1.6|n<100|
|keltner_d1_trend@v1|ETHUSD@H4|10Y|49|+0.18|-0.16..+0.52|1.4|n<100|
|keltner_d1_trend@v1|USDJPY@H4|5Y|30|+0.17|-0.48..+0.82|1.4|n<100|
|keltner_d1_trend@v1|USDJPY@H4|10Y|44|+0.15|-0.32..+0.62|1.3|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|10Y|47|+0.14|-0.32..+0.59|1.3|n<100|
|keltner_d1_trend@v1|US500@H4|5Y|21|+0.11|-0.28..+0.49|1.3|n<100|
|keltner_d1_trend@v1|GER40@H4|3Y|15|+0.10|-0.51..+0.71|1.2|n<100|
(+12 more → data/backtests.csv)
