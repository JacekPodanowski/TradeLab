# FAMILY nas100_monday_ny_long | GENERAL | versions 1/10
[GENERAL] Works on: NAS100. NAS100: long the New York session (12:00-17:00 UTC) on Mondays, flatten at 17:00. Source: EV Trading Labs, "NASDAQ-100 seasonality: day, month, session (14y)", 14.5y of M1 Dukascopy bars (Feb 2012 - Jul 2026, 4.2m candles). Monday is the strongest weekday (close-to-close 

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
|nas100_monday_ny_long@v1|NAS100@M1|1Y|52|+0.82|-0.67..+2.31|1.9|n<100|
|nas100_monday_ny_long@v1|NAS100@M15|1Y|52|+0.65|+0.01..+1.29|2.0|n<100|
|nas100_monday_ny_long@v1|NAS100@M15|5Y|257|+0.32|+0.02..+0.61|1.4|FAV|
|nas100_monday_ny_long@v1|NAS100@M15|3Y|155|+0.31|-0.05..+0.66|1.4|OPEN|
|nas100_monday_ny_long@v1|NAS100@M1|3Y|155|+0.27|-0.48..+1.02|1.3|OPEN|
|nas100_monday_ny_long@v1|NAS100@M1|5Y|257|+0.20|-0.38..+0.79|1.2|OPEN|
|nas100_monday_ny_long@v1|NAS100@M15|10Y|512|+0.08|-0.10..+0.26|1.1|OPEN|
|nas100_monday_ny_long@v1|NAS100@M1|10Y|510|-0.23|-0.55..+0.09|0.8|OPEN|
