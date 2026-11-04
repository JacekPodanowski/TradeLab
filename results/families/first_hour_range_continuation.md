# FAMILY first_hour_range_continuation | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100. When the first hour's range exceeds the daily ATR, the first-hour direction (close vs open of the first hour) continues to the close. Source: OptionAlpha SPY first-hour analysis (large opening range trend continuation).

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
|first_hour_range_continuation@v1|NAS100@M5|3Y|16|+0.68|-0.33..+1.69|2.3|n<100|
|first_hour_range_continuation@v1|NAS100@M5|10Y|57|+0.61|+0.01..+1.22|1.9|n<100|
|first_hour_range_continuation@v1|US500@M5|10Y|43|+0.60|-0.09..+1.29|2.0|n<100|
|first_hour_range_continuation@v1|NAS100@M5|5Y|19|+0.52|-0.34..+1.39|2.0|n<100|
|first_hour_range_continuation@v1|US500@M5|3Y|11|+0.34|-0.74..+1.43|1.7|n<100|
|first_hour_range_continuation@v1|US500@M5|5Y|18|+0.26|-0.43..+0.95|1.5|n<100|
|first_hour_range_continuation@v1|NAS100@M5|1Y|6|-0.09|-0.98..+0.80|0.8|n<100|
|first_hour_range_continuation@v1|US500@M5|1Y|5|-0.63|-1.30..+0.04|0.2|n<100|
