# FAMILY index_sma200_timing | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100, GER40. Faber's 10-month (200-day) moving-average timing rule: hold long while the close is above its 200-day SMA, be flat (cash) while it is below. The daily SMA is read on H4 bars; enter on the bar that closes back above it, exit on the bar that closes below it. N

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
|index_sma200_timing@v1|US500@H4|1Y|3|+0.74|-1.79..+3.27|9.9|n<100|
|index_sma200_timing@v1|US500@H4|3Y|11|+0.60|-0.33..+1.52|7.4|n<100|
|index_sma200_timing@v1|NAS100@H4|1Y|5|+0.41|-0.57..+1.38|11.0|n<100|
|index_sma200_timing@v1|GER40@H4|3Y|10|+0.38|-0.19..+0.95|9.1|n<100|
|index_sma200_timing@v1|NAS100@H4|3Y|8|+0.32|-0.22..+0.86|10.8|n<100|
|index_sma200_timing@v1|NAS100@H4|5Y|17|+0.22|-0.10..+0.53|4.1|n<100|
|index_sma200_timing@v1|GER40@H4|5Y|23|+0.21|-0.07..+0.49|4.4|n<100|
|index_sma200_timing@v1|NAS100@H4|10Y|44|+0.13|-0.06..+0.32|2.3|n<100|
|index_sma200_timing@v1|US500@H4|5Y|32|+0.13|-0.18..+0.44|2.1|n<100|
|index_sma200_timing@v1|US500@H4|10Y|60|+0.07|-0.11..+0.25|1.5|n<100|
|index_sma200_timing@v1|GER40@H4|10Y|52|+0.06|-0.08..+0.21|1.6|n<100|
|index_sma200_timing@v1|GER40@H4|1Y|5|0.00|-0.13..+0.14|1.1|n<100|
