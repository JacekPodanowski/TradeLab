# FAMILY index_trend_hold | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40, UK100, JP225. Hold a long while the daily close is above its EMA(50) computed through yesterday; go flat when it closes below. One decision per day at the open, position carried overnight; the only exit is the trend flip (no intraday stop). Source: github.co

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
|index_trend_hold@v1|JP225@H4|1Y|13|+0.47|-0.10..+1.03|5.0|n<100|
|index_trend_hold@v1|UK100@H4|1Y|17|+0.21|-0.06..+0.47|3.1|n<100|
|index_trend_hold@v1|JP225@H4|3Y|67|+0.10|-0.07..+0.26|1.8|n<100|
|index_trend_hold@v1|US500@H4|3Y|59|+0.08|-0.07..+0.22|1.6|n<100|
|index_trend_hold@v1|NAS100@H4|3Y|65|+0.07|-0.08..+0.22|1.4|n<100|
|index_trend_hold@v1|GER40@H4|3Y|64|+0.06|-0.06..+0.18|1.6|n<100|
|index_trend_hold@v1|NAS100@H4|5Y|103|+0.05|-0.06..+0.17|1.4|OPEN|
|index_trend_hold@v1|NAS100@H4|1Y|22|+0.04|-0.13..+0.22|1.3|n<100|
|index_trend_hold@v1|US500@H4|1Y|23|+0.03|-0.13..+0.18|1.2|n<100|
|index_trend_hold@v1|US500@H4|5Y|109|+0.02|-0.06..+0.11|1.2|OPEN|
|index_trend_hold@v1|GER40@H4|5Y|116|+0.02|-0.06..+0.10|1.2|OPEN|
|index_trend_hold@v1|NAS100@H4|10Y|217|+0.01|-0.07..+0.08|1.0|OPEN|
|index_trend_hold@v1|JP225@H4|5Y|136|0.00|-0.09..+0.08|1.0|OPEN|
|index_trend_hold@v1|GER40@H4|10Y|236|-0.01|-0.07..+0.04|0.9|OPEN|
|index_trend_hold@v1|JP225@H4|10Y|242|-0.03|-0.09..+0.03|0.8|OPEN|
|index_trend_hold@v1|GER40@H4|1Y|25|-0.03|-0.11..+0.05|0.7|n<100|
|index_trend_hold@v1|US500@H4|10Y|221|-0.03|-0.09..+0.02|0.8|OPEN|
|index_trend_hold@v1|UK100@H4|3Y|107|-0.04|-0.08..+0.01|0.7|OPEN|
|index_trend_hold@v1|UK100@H4|5Y|161|-0.05|-0.09..-0.01|0.6|AVOID|
|index_trend_hold@v1|UK100@H4|10Y|299|-0.06|-0.08..-0.03|0.5|AVOID|
