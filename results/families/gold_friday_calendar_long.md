# FAMILY gold_friday_calendar_long | GENERAL | versions 4/10
[GENERAL] Works on: XAUUSD. The control of v3: buy gold at Monday's, Tuesday's or Wednesday's US close (~21:00 UTC), hold 24 hours, not when the last 14 hours run more than 1.1x the last 100 hours' range. If these days earn what Thursday earns, v3 is gold's drift, not the Friday calendar.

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
|gold_friday_calendar_long@v3|XAUUSD@H1|1Y|36|+0.20|+0.01..+0.39|2.1|n<100|
|gold_friday_calendar_long@v3|XAUUSD@H1|3Y|108|+0.16|+0.04..+0.28|1.7|FAV|
|gold_friday_calendar_long@v3|XAUUSD@H1|5Y|184|+0.11|+0.02..+0.20|1.5|FAV|
|gold_friday_calendar_long@v2|XAUUSD@H1|3Y|130|+0.10|-0.01..+0.21|1.4|OPEN|
|gold_friday_calendar_long@v1|XAUUSD@H1|1Y|49|+0.10|-0.07..+0.26|1.4|n<100|
|gold_friday_calendar_long@v2|XAUUSD@H1|1Y|49|+0.10|-0.07..+0.26|1.4|n<100|
|gold_friday_calendar_long@v3|XAUUSD@H1|10Y|358|+0.09|+0.02..+0.15|1.4|FAV|
|gold_friday_calendar_long@v2|XAUUSD@H1|5Y|138|+0.09|-0.02..+0.19|1.3|OPEN|
|gold_friday_calendar_long@v1|XAUUSD@H1|3Y|151|+0.08|-0.01..+0.18|1.4|OPEN|
|gold_friday_calendar_long@v4|XAUUSD@H1|3Y|301|+0.08|+0.02..+0.15|1.4|FAV|
|gold_friday_calendar_long@v4|XAUUSD@H1|1Y|97|+0.08|-0.03..+0.19|1.4|n<100|
|gold_friday_calendar_long@v1|XAUUSD@H1|5Y|254|+0.06|-0.01..+0.14|1.2|OPEN|
|gold_friday_calendar_long@v1|XAUUSD@H1|10Y|507|+0.06|+0.01..+0.11|1.2|FAV|
|gold_friday_calendar_long@v2|XAUUSD@H1|10Y|234|+0.06|-0.02..+0.13|1.2|OPEN|
|gold_friday_calendar_long@v4|XAUUSD@H1|5Y|502|+0.04|-0.01..+0.09|1.2|OPEN|
|gold_friday_calendar_long@v4|XAUUSD@H1|10Y|999|0.00|-0.04..+0.03|1.0|OPEN|
