# FAMILY intraday_momentum | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US30. The return from the previous 16:00 close to 10:00 NY predicts the direction of the last half hour (Gao, Han, Li & Zhou, JFE 2018). Enter at 15:30 in that direction, exit at 15:59. Stronger on volatile days, so a minimum move filter is applied.

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|intraday_momentum@v1|NAS100@M5|1Y|181|-0.06|-0.27..+0.15|0.9|OPEN|
|intraday_momentum@v1|NAS100@M15|3Y|530|-0.07|-0.12..-0.01|0.8|AVOID|
|intraday_momentum@v1|NAS100@M30|3Y|531|-0.08|-0.14..-0.01|0.8|AVOID|
|intraday_momentum@v1|NAS100@M30|1Y|182|-0.08|-0.19..+0.03|0.8|OPEN|
|intraday_momentum@v1|NAS100@M5|3Y|529|-0.08|-0.20..+0.03|0.9|OPEN|
|intraday_momentum@v1|NAS100@M15|1Y|182|-0.10|-0.19..-0.01|0.7|AVOID|
