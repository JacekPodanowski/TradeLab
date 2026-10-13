# FAMILY gold_friday_calendar_long | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Buy gold at Thursday's US close (~21:00 UTC) and hold through Friday, exit at Friday's close. The Friday calendar-drift long. Revisits the earlier draft xauusd_friday_long with new evidence (23 years of daily gold, and a CFD cost that is ~8x smaller than the 0.10% round t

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
|gold_friday_calendar_long@v1|XAUUSD@H1|1Y|49|+0.10|-0.07..+0.26|1.4|n<100|
|gold_friday_calendar_long@v1|XAUUSD@H1|3Y|151|+0.08|-0.01..+0.18|1.4|OPEN|
|gold_friday_calendar_long@v1|XAUUSD@H1|5Y|254|+0.06|-0.01..+0.14|1.2|OPEN|
|gold_friday_calendar_long@v1|XAUUSD@H1|10Y|507|+0.06|+0.01..+0.11|1.2|FAV|
