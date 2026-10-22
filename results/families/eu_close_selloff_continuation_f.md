# FAMILY eu_close_selloff_continuation_f | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. From formation eu_close_selloff_continuation, the Lab's recipe for a real edge whose 1-ATR trade failed (formations/to_strategy.py).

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
|eu_close_selloff_continuation_f@v1|US500@M15|1Y|10|+0.66|-0.14..+1.45|2.9|n<100|
|eu_close_selloff_continuation_f@v1|NAS100@M15|1Y|21|+0.30|-0.10..+0.70|2.0|n<100|
|eu_close_selloff_continuation_f@v1|US500@M15|10Y|102|+0.23|+0.02..+0.44|1.5|FAV|
|eu_close_selloff_continuation_f@v1|NAS100@M15|10Y|211|+0.20|+0.06..+0.33|1.4|FAV|
|eu_close_selloff_continuation_f@v1|NAS100@M15|3Y|63|+0.17|-0.07..+0.41|1.4|n<100|
|eu_close_selloff_continuation_f@v1|US500@M15|3Y|22|+0.17|-0.32..+0.65|1.3|n<100|
|eu_close_selloff_continuation_f@v1|US500@M15|5Y|55|+0.14|-0.14..+0.43|1.3|n<100|
|eu_close_selloff_continuation_f@v1|NAS100@M15|5Y|128|+0.12|-0.05..+0.29|1.3|OPEN|
