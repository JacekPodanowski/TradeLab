# FAMILY tokyo_fix_gotobi | GENERAL | versions 4/10
[GENERAL] Works on: USDJPY, EURJPY, GBPJPY. On gotobi days (5th/10th/15th/20th/25th, rolled back to the previous business day when they fall on a weekend) and the last business day of the month, sell at the 09:55 JST Tokyo fix and exit 25 minutes later (the 10:20 JST open). 30-pip protective stop (v

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|tokyo_fix_gotobi@v1|✕|1|0|-1.07|-|0.0|-1.1|-|n<100|
|tokyo_fix_gotobi@v3|◆|3|0|-0.15|-|0.0|-0.4|-|n<100|
|tokyo_fix_gotobi@v4|◆|3|0|-0.05|-|0.0|-0.2|-|n<100|
|tokyo_fix_gotobi@v5|★|3|0|-0.13|-|0.0|-0.4|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|tokyo_fix_gotobi@v4|GBPJPY@M5|1|-0.03|-|n<100|
|tokyo_fix_gotobi@v3|USDJPY@M5|1|-0.03|-|n<100|
|tokyo_fix_gotobi@v4|EURJPY@M5|1|-0.04|-|n<100|
|tokyo_fix_gotobi@v5|USDJPY@M5|1|-0.05|-|n<100|
|tokyo_fix_gotobi@v4|USDJPY@M5|1|-0.09|-|n<100|
|tokyo_fix_gotobi@v5|GBPJPY@M5|1|-0.14|-|n<100|
|tokyo_fix_gotobi@v3|GBPJPY@M5|1|-0.17|-|n<100|
|tokyo_fix_gotobi@v5|EURJPY@M5|1|-0.19|-|n<100|
|tokyo_fix_gotobi@v3|EURJPY@M5|1|-0.24|-|n<100|
|tokyo_fix_gotobi@v1|GBPJPY@M5|1|-1.07|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|tokyo_fix_gotobi@v1|SL|1|-1.07|
|tokyo_fix_gotobi@v3|TIME|3|-0.15|
|tokyo_fix_gotobi@v4|TIME|3|-0.05|
|tokyo_fix_gotobi@v5|TIME|3|-0.13|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/tokyo_fix_gotobi_equity.svg) ![hours](../charts/tokyo_fix_gotobi_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|tokyo_fix_gotobi@v1|USDJPY@M5|1Y|54|+0.31|+0.14..+0.47|3.2|n<100|
|tokyo_fix_gotobi@v3|USDJPY@M5|1Y|58|+0.30|+0.15..+0.45|3.3|n<100|
|tokyo_fix_gotobi@v3|GBPJPY@M5|1Y|58|+0.25|+0.09..+0.41|2.4|n<100|
|tokyo_fix_gotobi@v1|GBPJPY@M5|1Y|54|+0.24|+0.07..+0.41|2.3|n<100|
|tokyo_fix_gotobi@v3|EURJPY@M5|1Y|58|+0.24|+0.10..+0.37|2.8|n<100|
|tokyo_fix_gotobi@v1|EURJPY@M5|1Y|54|+0.23|+0.09..+0.38|2.7|n<100|
|tokyo_fix_gotobi@v2|GBPJPY@M5|10Y|713|+0.22|-0.09..+0.53|2.0|OPEN|
|tokyo_fix_gotobi@v1|USDJPY@M5|3Y|164|+0.21|+0.12..+0.31|2.2|FAV|
|tokyo_fix_gotobi@v5|USDJPY@M5|1Y|54|+0.21|+0.10..+0.32|3.4|n<100|
|tokyo_fix_gotobi@v3|USDJPY@M5|3Y|177|+0.21|+0.12..+0.29|2.2|FAV|
|tokyo_fix_gotobi@v1|USDJPY@M5|5Y|271|+0.20|+0.13..+0.26|2.3|FAV|
|tokyo_fix_gotobi@v3|USDJPY@M5|5Y|291|+0.19|+0.13..+0.25|2.2|FAV|
|tokyo_fix_gotobi@v1|EURJPY@M5|3Y|164|+0.19|+0.11..+0.27|2.2|FAV|
|tokyo_fix_gotobi@v3|EURJPY@M5|3Y|177|+0.18|+0.11..+0.26|2.2|FAV|
|tokyo_fix_gotobi@v4|EURJPY@M5|3Y|164|+0.17|+0.08..+0.26|1.9|FAV|
|tokyo_fix_gotobi@v2|USDJPY@M5|5Y|357|+0.17|+0.11..+0.23|2.0|FAV|
|tokyo_fix_gotobi@v1|EURJPY@M5|5Y|271|+0.17|+0.11..+0.23|2.2|FAV|
|tokyo_fix_gotobi@v5|GBPJPY@M5|1Y|54|+0.17|+0.05..+0.28|2.4|n<100|
|tokyo_fix_gotobi@v3|EURJPY@M5|5Y|291|+0.16|+0.10..+0.22|2.1|FAV|
|tokyo_fix_gotobi@v2|USDJPY@M5|3Y|213|+0.16|+0.08..+0.24|1.8|FAV|
(+40 more → data/backtests.csv)
