# FAMILY ger40_late_lunch_long | GENERAL | versions 1/10
[GENERAL] Works on: GER40. Long-only DAX trend variant with an afternoon entry and an overnight hold. Buy at 13:30 Europe/Berlin when the close is above EMA(6); sell at 08:00 the next morning or on a +1.5% target. Monday-Thursday only; June, July and August are excluded. No stop in the source. Sourc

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
|ger40_late_lunch_long@v1|GER40@M30|1Y|79|+0.11|-0.06..+0.27|1.3|n<100|
|ger40_late_lunch_long@v1|GER40@M30|5Y|425|+0.06|-0.02..+0.14|1.2|OPEN|
|ger40_late_lunch_long@v1|GER40@M30|3Y|243|+0.05|-0.05..+0.16|1.1|OPEN|
|ger40_late_lunch_long@v1|GER40@M30|10Y|808|+0.04|-0.02..+0.09|1.1|OPEN|
