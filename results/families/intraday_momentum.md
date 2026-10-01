# FAMILY intraday_momentum | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US30. The return from the previous 16:00 close to 10:00 NY predicts the direction of the last half hour (Gao, Han, Li & Zhou, JFE 2018). Enter at 15:30 in that direction, exit at 15:59. Stronger on volatile days, so a minimum move filter is applied.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|intraday_momentum@v1|★|2|0|-0.60|-|0.0|-1.2|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|intraday_momentum@v1|NAS100@M15|1|-0.07|-|n<100|
|intraday_momentum@v1|NAS100@M30|1|-1.13|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|intraday_momentum@v1|FLATTEN|1|-0.07|
|intraday_momentum@v1|SL|1|-1.13|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/intraday_momentum_equity.svg) ![hours](../charts/intraday_momentum_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|intraday_momentum@v1|NAS100@M5|1Y|184|-0.07|-0.24..+0.10|0.9|OPEN|
|intraday_momentum@v1|NAS100@M30|1Y|185|-0.07|-0.16..+0.02|0.8|OPEN|
|intraday_momentum@v1|NAS100@M15|3Y|533|-0.07|-0.11..-0.03|0.7|AVOID|
|intraday_momentum@v1|NAS100@M30|3Y|534|-0.08|-0.13..-0.02|0.8|AVOID|
|intraday_momentum@v1|NAS100@M5|3Y|532|-0.08|-0.18..+0.01|0.9|OPEN|
|intraday_momentum@v1|NAS100@M15|1Y|185|-0.10|-0.18..-0.03|0.6|AVOID|
