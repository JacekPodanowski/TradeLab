# FAMILY xauusd_friday_drift_long | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long gold from the Friday open to the Friday 22:00 UTC close: evtradelabs measured +0.138% mean daily drift on Friday (5,255 days, 2006-2026, p<0.001, survives Bonferroni), +0.177% (2006-2016) and +0.099% (2016-2026). Revisits the failed gold_friday_calendar_long line wit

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
|xauusd_friday_drift_long@v1|XAUUSD@H1|1Y|50|+0.37|-0.19..+0.92|1.5|n<100|
|xauusd_friday_drift_long@v1|XAUUSD@H1|3Y|152|+0.23|-0.10..+0.57|1.3|OPEN|
|xauusd_friday_drift_long@v1|XAUUSD@H1|5Y|253|+0.21|-0.05..+0.47|1.3|OPEN|
|xauusd_friday_drift_long@v1|XAUUSD@H1|10Y|507|+0.12|-0.06..+0.29|1.2|OPEN|
