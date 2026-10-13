# FAMILY tokyo_fix_gotobi | GENERAL | versions 1/10
[GENERAL] Works on: USDJPY, EURJPY, GBPJPY. On gotobi days (5th/10th/15th/20th/25th, rolled back to the previous business day when they fall on a weekend) and the last business day of the month, sell at the 09:55 JST Tokyo fix and exit 25 minutes later (the 10:20 JST open). 20-pip protective stop, n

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
|tokyo_fix_gotobi@v1|USDJPY@M5|1Y|54|+0.31|+0.14..+0.47|3.2|n<100|
|tokyo_fix_gotobi@v1|GBPJPY@M5|1Y|54|+0.24|+0.07..+0.41|2.3|n<100|
|tokyo_fix_gotobi@v1|EURJPY@M5|1Y|54|+0.23|+0.09..+0.38|2.7|n<100|
|tokyo_fix_gotobi@v1|USDJPY@M5|3Y|164|+0.21|+0.12..+0.31|2.2|FAV|
|tokyo_fix_gotobi@v1|USDJPY@M5|5Y|271|+0.20|+0.13..+0.26|2.3|FAV|
|tokyo_fix_gotobi@v1|EURJPY@M5|3Y|164|+0.19|+0.11..+0.27|2.2|FAV|
|tokyo_fix_gotobi@v1|EURJPY@M5|5Y|271|+0.17|+0.11..+0.23|2.2|FAV|
|tokyo_fix_gotobi@v1|GBPJPY@M5|3Y|164|+0.14|+0.04..+0.23|1.6|FAV|
|tokyo_fix_gotobi@v1|GBPJPY@M5|5Y|271|+0.13|+0.07..+0.20|1.7|FAV|
|tokyo_fix_gotobi@v1|USDJPY@M5|10Y|543|+0.10|+0.06..+0.14|1.7|FAV|
|tokyo_fix_gotobi@v1|EURJPY@M5|10Y|543|+0.08|+0.04..+0.11|1.5|FAV|
|tokyo_fix_gotobi@v1|GBPJPY@M5|10Y|543|+0.05|+0.01..+0.10|1.3|FAV|
