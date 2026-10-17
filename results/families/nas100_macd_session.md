# FAMILY nas100_macd_session | GENERAL | versions 2/10
[GENERAL] Works on: NAS100 H1. v1 (the MACD histogram crossing zero, 14:00-20:00 UTC, 2.5 ATR stop, 3 ATR target, 48 bars) and one change: a long only while the daily close is above its level of 252 days ago, a short only while it is below (the 12-month return, K-trends-009).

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
|nas100_macd_session@v2|NAS100@H1|5Y|360|+0.09|+0.01..+0.18|1.2|FAV|
|nas100_macd_session@v1|NAS100@H1|5Y|599|+0.08|+0.01..+0.15|1.2|FAV|
|nas100_macd_session@v2|NAS100@H1|3Y|225|+0.07|-0.05..+0.18|1.1|OPEN|
|nas100_macd_session@v1|NAS100@H1|3Y|361|+0.05|-0.04..+0.14|1.1|OPEN|
|nas100_macd_session@v2|NAS100@H1|10Y|648|+0.03|-0.03..+0.10|1.1|OPEN|
|nas100_macd_session@v1|NAS100@H1|10Y|1180|-0.03|-0.08..+0.02|0.9|OPEN|
|nas100_macd_session@v2|NAS100@H1|1Y|75|-0.03|-0.23..+0.16|0.9|n<100|
|nas100_macd_session@v1|NAS100@H1|1Y|119|-0.05|-0.21..+0.11|0.9|OPEN|
