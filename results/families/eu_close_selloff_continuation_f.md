# FAMILY eu_close_selloff_continuation_f | GENERAL | versions 5/10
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
|eu_close_selloff_continuation_f@v3|US500@M15|1Y|10|+0.66|-0.14..+1.45|2.9|n<100|
|eu_close_selloff_continuation_f@v5|US500@M15|1Y|7|+0.61|-0.43..+1.64|2.7|n<100|
|eu_close_selloff_continuation_f@v4|US500@M15|1Y|15|+0.47|-0.08..+1.02|2.5|n<100|
|eu_close_selloff_continuation_f@v5|NAS100@M15|1Y|14|+0.36|-0.21..+0.94|2.1|n<100|
|eu_close_selloff_continuation_f@v5|US500@M15|3Y|15|+0.36|-0.25..+0.97|1.8|n<100|
|eu_close_selloff_continuation_f@v1|NAS100@M15|1Y|21|+0.30|-0.10..+0.70|2.0|n<100|
|eu_close_selloff_continuation_f@v3|NAS100@M15|1Y|21|+0.29|-0.11..+0.69|2.0|n<100|
|eu_close_selloff_continuation_f@v5|US500@M15|10Y|78|+0.27|+0.03..+0.51|1.6|n<100|
|eu_close_selloff_continuation_f@v5|US500@M15|5Y|45|+0.24|-0.07..+0.56|1.5|n<100|
|eu_close_selloff_continuation_f@v5|NAS100@M15|10Y|159|+0.24|+0.08..+0.40|1.6|FAV|
|eu_close_selloff_continuation_f@v1|US500@M15|10Y|102|+0.23|+0.02..+0.44|1.5|FAV|
|eu_close_selloff_continuation_f@v5|NAS100@M15|3Y|47|+0.21|-0.07..+0.50|1.5|n<100|
|eu_close_selloff_continuation_f@v5|NAS100@M15|5Y|95|+0.21|+0.01..+0.41|1.5|n<100|
|eu_close_selloff_continuation_f@v3|US500@M15|10Y|107|+0.20|0.00..+0.40|1.4|FAV|
|eu_close_selloff_continuation_f@v4|US500@M15|10Y|175|+0.20|+0.05..+0.35|1.5|FAV|
|eu_close_selloff_continuation_f@v3|NAS100@M15|3Y|65|+0.20|-0.04..+0.44|1.5|n<100|
|eu_close_selloff_continuation_f@v1|NAS100@M15|10Y|211|+0.20|+0.06..+0.33|1.4|FAV|
|eu_close_selloff_continuation_f@v3|NAS100@M15|10Y|227|+0.19|+0.06..+0.32|1.4|FAV|
|eu_close_selloff_continuation_f@v1|NAS100@M15|3Y|63|+0.17|-0.07..+0.41|1.4|n<100|
(+20 more → data/backtests.csv)
