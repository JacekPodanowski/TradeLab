# FAMILY opening_range_breakout | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Break of the first 20-min range (09:30-09:50 America/New_York), long above / short below the range with a stop 2x ATR and a 0.5R target, time exit same session; max 3 positions. Source: sam-bateman/trading-orb (GitHub), logic portable from stocks to index CFDs.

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
|opening_range_breakout@v1|NAS100@M5|5Y|3824|+0.09|+0.05..+0.14|1.1|FAV|
|opening_range_breakout@v1|US500@M5|5Y|3827|+0.05|0.00..+0.10|1.1|FAV|
|opening_range_breakout@v1|NAS100@M5|3Y|2291|+0.04|-0.02..+0.10|1.1|OPEN|
|opening_range_breakout@v1|US500@M5|3Y|2303|+0.01|-0.05..+0.06|1.0|OPEN|
|opening_range_breakout@v1|NAS100@M5|10Y|7624|0.00|-0.03..+0.03|1.0|OPEN|
|opening_range_breakout@v1|US500@M5|1Y|771|0.00|-0.10..+0.09|1.0|OPEN|
|opening_range_breakout@v1|NAS100@M5|1Y|755|-0.01|-0.10..+0.08|1.0|OPEN|
|opening_range_breakout@v1|US500@M5|10Y|7655|-0.09|-0.13..-0.06|0.9|AVOID|
