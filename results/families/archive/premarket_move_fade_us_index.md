# FAMILY premarket_move_fade_us_index | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Measure the 08:00-09:30 ET move of the US index vs its 08:00 open. If it is at least 0.40% down, buy on the next bar's open; if it is at least 0.40% up, sell short. Exit at 10:15 ET; source has no stop and no target, one trade a day. The draft adds a 10-ATR M1 stop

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
|premarket_move_fade_us_index@v1|NAS100@M1|1Y|28|+0.14|-0.17..+0.45|1.4|n<100|
|premarket_move_fade_us_index@v1|US500@M1|1Y|12|+0.13|-0.39..+0.65|1.6|n<100|
|premarket_move_fade_us_index@v1|NAS100@M1|3Y|109|+0.08|-0.08..+0.24|1.2|OPEN|
|premarket_move_fade_us_index@v1|NAS100@M1|5Y|241|+0.04|-0.06..+0.15|1.1|OPEN|
|premarket_move_fade_us_index@v1|NAS100@M1|10Y|347|+0.03|-0.06..+0.12|1.1|OPEN|
|premarket_move_fade_us_index@v1|US500@M1|5Y|152|+0.01|-0.10..+0.13|1.0|OPEN|
|premarket_move_fade_us_index@v1|US500@M1|3Y|67|0.00|-0.17..+0.18|1.0|n<100|
|premarket_move_fade_us_index@v1|US500@M1|10Y|229|-0.05|-0.14..+0.04|0.9|OPEN|
