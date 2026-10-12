# FAMILY h_turnaround_tuesday | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Mean reversion after a down Monday: if Monday's close is below the previous trading day's close, buy at Monday's close and hold until the first close above the previous day's high. The source uses no stop (risk is controlled by position size); we add a wide 4-ATR s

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
|h_turnaround_tuesday@v1|NAS100@H4|1Y|14|+0.23|+0.03..+0.42|4.0|n<100|
|h_turnaround_tuesday@v1|US500@H4|1Y|14|+0.19|0.00..+0.38|3.6|n<100|
|h_turnaround_tuesday@v1|NAS100@H4|5Y|85|+0.13|+0.03..+0.23|1.8|n<100|
|h_turnaround_tuesday@v1|NAS100@H4|3Y|43|+0.11|-0.03..+0.24|1.7|n<100|
|h_turnaround_tuesday@v1|NAS100@H4|10Y|172|+0.09|+0.02..+0.16|1.5|FAV|
|h_turnaround_tuesday@v1|US500@H4|5Y|86|+0.08|-0.02..+0.17|1.4|n<100|
|h_turnaround_tuesday@v1|US500@H4|10Y|178|+0.04|-0.03..+0.11|1.2|OPEN|
|h_turnaround_tuesday@v1|US500@H4|3Y|42|+0.02|-0.12..+0.17|1.1|n<100|
