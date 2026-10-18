# FAMILY nas100_macd_session | GENERAL | versions 4/10
[GENERAL] Works on: NAS100 H1. v1 (the MACD histogram crossing zero, 14:00-20:00 UTC, 2.5 ATR stop, 3 ATR target, 48 bars) and one change: a long only while the daily close is above its level of 252 days ago, a short only while it is below (the 12-month return, K-trends-009). v4: v2 and one change: 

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
|nas100_macd_session@v3|NAS100@H1|1Y|4|+0.60|-0.67..+1.88|3.3|n<100|
|nas100_macd_session@v3|NAS100@H1|5Y|187|+0.14|+0.02..+0.26|1.3|FAV|
|nas100_macd_session@v3|NAS100@H1|3Y|113|+0.13|-0.03..+0.29|1.3|OPEN|
|nas100_macd_session@v4|NAS100@H1|5Y|269|+0.11|+0.01..+0.21|1.3|FAV|
|nas100_macd_session@v2|NAS100@H1|5Y|360|+0.09|+0.01..+0.18|1.2|FAV|
|nas100_macd_session@v3|NAS100@H1|10Y|337|+0.09|0.00..+0.18|1.2|FAV|
|nas100_macd_session@v4|NAS100@H1|10Y|485|+0.08|+0.01..+0.16|1.2|FAV|
|nas100_macd_session@v1|NAS100@H1|5Y|599|+0.08|+0.01..+0.15|1.2|FAV|
|nas100_macd_session@v4|NAS100@H1|3Y|185|+0.07|-0.05..+0.19|1.2|OPEN|
|nas100_macd_session@v2|NAS100@H1|3Y|225|+0.07|-0.05..+0.18|1.1|OPEN|
|nas100_macd_session@v1|NAS100@H1|3Y|361|+0.05|-0.04..+0.14|1.1|OPEN|
|nas100_macd_session@v2|NAS100@H1|10Y|648|+0.03|-0.03..+0.10|1.1|OPEN|
|nas100_macd_session@v1|NAS100@H1|10Y|1180|-0.03|-0.08..+0.02|0.9|OPEN|
|nas100_macd_session@v2|NAS100@H1|1Y|75|-0.03|-0.23..+0.16|0.9|n<100|
|nas100_macd_session@v4|NAS100@H1|1Y|52|-0.03|-0.27..+0.20|0.9|n<100|
|nas100_macd_session@v1|NAS100@H1|1Y|119|-0.05|-0.21..+0.11|0.9|OPEN|
