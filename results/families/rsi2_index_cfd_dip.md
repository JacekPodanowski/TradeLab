# FAMILY rsi2_index_cfd_dip | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Long only. Buy a short, sharp pullback inside an uptrend: daily close above the 200-day average AND the 2-period daily RSI below 10. Exit at the first close back above the 5-day average, at most 20 sessions later. 3-ATR emergency stop (the source's tested stand-in 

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
|rsi2_index_cfd_dip@v1|US500@H4|1Y|12|+0.46|+0.16..+0.75|6.4|n<100|
|rsi2_index_cfd_dip@v1|NAS100@H4|1Y|12|+0.23|-0.18..+0.64|1.9|n<100|
|rsi2_index_cfd_dip@v1|US500@H4|3Y|44|+0.23|+0.05..+0.40|2.1|n<100|
|rsi2_index_cfd_dip@v1|US500@H4|5Y|59|+0.13|-0.04..+0.30|1.5|n<100|
|rsi2_index_cfd_dip@v1|US500@H4|10Y|105|+0.07|-0.06..+0.20|1.2|OPEN|
|rsi2_index_cfd_dip@v1|NAS100@H4|5Y|58|+0.05|-0.12..+0.22|1.2|n<100|
|rsi2_index_cfd_dip@v1|NAS100@H4|3Y|45|+0.04|-0.16..+0.23|1.1|n<100|
|rsi2_index_cfd_dip@v1|NAS100@H4|10Y|107|0.00|-0.13..+0.14|1.0|OPEN|
