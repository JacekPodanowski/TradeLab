# FAMILY gap_down_continuation_ny_open | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40. When the NY cash open gaps down by more than $gap_min (default 0.5%) versus the previous session close, enter short at the open and hold one hour: large down-gaps continued for the first hour in the talalmalikllc market-anomaly replication (edge +7.2 pts at 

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
|gap_down_continuation_ny_open@v1|NAS100@M5|3Y|126|+0.14|-0.18..+0.47|1.2|OPEN|
|gap_down_continuation_ny_open@v1|NAS100@M5|5Y|253|+0.12|-0.11..+0.35|1.2|OPEN|
|gap_down_continuation_ny_open@v1|GER40@M5|3Y|155|+0.05|-0.14..+0.23|1.1|OPEN|
|gap_down_continuation_ny_open@v1|GER40@M5|5Y|272|+0.02|-0.11..+0.16|1.0|OPEN|
|gap_down_continuation_ny_open@v1|US500@M5|5Y|197|0.00|-0.22..+0.22|1.0|OPEN|
|gap_down_continuation_ny_open@v1|US500@M5|3Y|90|-0.05|-0.35..+0.26|0.9|n<100|
|gap_down_continuation_ny_open@v1|GER40@M5|1Y|57|-0.05|-0.36..+0.26|0.9|n<100|
|gap_down_continuation_ny_open@v1|GER40@M5|10Y|529|-0.06|-0.15..+0.04|0.9|OPEN|
|gap_down_continuation_ny_open@v1|NAS100@M5|10Y|427|-0.12|-0.28..+0.04|0.8|OPEN|
|gap_down_continuation_ny_open@v1|US500@M5|10Y|337|-0.20|-0.35..-0.05|0.7|AVOID|
|gap_down_continuation_ny_open@v1|US500@M5|1Y|35|-0.49|-0.83..-0.16|0.4|n<100|
|gap_down_continuation_ny_open@v1|NAS100@M5|1Y|43|-0.54|-0.82..-0.26|0.4|n<100|
