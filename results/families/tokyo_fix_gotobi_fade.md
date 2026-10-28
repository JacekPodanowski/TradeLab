# FAMILY tokyo_fix_gotobi_fade | GENERAL | versions 1/10
[GENERAL] Works on: USDJPY, EURJPY. Short JPY crosses at the 09:55 JST Tokyo fix on settlement days only (gotobi: 5/10/15/20/25, plus the last business day of the month), exit ~30 min later. Evidence: 1kPips (2019-Sep2026, 549 events) short at 09:55 exit 25 min: USDJPY +3.7 pips mean, t=7.4, 7/7 yea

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
|tokyo_fix_gotobi_fade@v1|USDJPY@M1|1Y|58|+0.24|+0.09..+0.40|2.5|n<100|
|tokyo_fix_gotobi_fade@v1|USDJPY@M5|1Y|58|+0.24|+0.09..+0.40|2.5|n<100|
|tokyo_fix_gotobi_fade@v1|EURJPY@M1|1Y|58|+0.21|+0.08..+0.33|2.4|n<100|
|tokyo_fix_gotobi_fade@v1|EURJPY@M5|1Y|58|+0.21|+0.08..+0.33|2.4|n<100|
|tokyo_fix_gotobi_fade@v1|USDJPY@M1|3Y|177|+0.19|+0.10..+0.28|2.0|FAV|
|tokyo_fix_gotobi_fade@v1|USDJPY@M5|3Y|177|+0.19|+0.10..+0.28|2.0|FAV|
|tokyo_fix_gotobi_fade@v1|USDJPY@M1|5Y|291|+0.18|+0.12..+0.25|2.1|FAV|
|tokyo_fix_gotobi_fade@v1|USDJPY@M5|5Y|291|+0.18|+0.12..+0.25|2.1|FAV|
|tokyo_fix_gotobi_fade@v1|EURJPY@M1|3Y|177|+0.16|+0.08..+0.24|2.0|FAV|
|tokyo_fix_gotobi_fade@v1|EURJPY@M5|3Y|177|+0.16|+0.08..+0.24|2.0|FAV|
|tokyo_fix_gotobi_fade@v1|EURJPY@M1|5Y|291|+0.15|+0.10..+0.21|2.0|FAV|
|tokyo_fix_gotobi_fade@v1|EURJPY@M5|5Y|291|+0.15|+0.10..+0.21|2.0|FAV|
|tokyo_fix_gotobi_fade@v1|USDJPY@M1|10Y|585|+0.11|+0.07..+0.15|1.7|FAV|
|tokyo_fix_gotobi_fade@v1|USDJPY@M5|10Y|585|+0.11|+0.07..+0.15|1.7|FAV|
|tokyo_fix_gotobi_fade@v1|EURJPY@M1|10Y|585|+0.08|+0.04..+0.11|1.5|FAV|
|tokyo_fix_gotobi_fade@v1|EURJPY@M5|10Y|585|+0.08|+0.04..+0.11|1.5|FAV|
