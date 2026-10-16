# FAMILY opex_week_long | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40. Stocks with active options earn abnormally high weekly returns during the monthly option-expiration week (the week of the 3rd Friday). Buy at the start of the OPEX week (Monday) and exit at the close of the week (Friday). Approximates the OPEX week as the Mo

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
|opex_week_long@v1|US500@H4|3Y|36|+0.38|-0.05..+0.81|1.8|n<100|
|opex_week_long@v1|NAS100@H4|3Y|36|+0.29|-0.16..+0.75|1.6|n<100|
|opex_week_long@v1|NAS100@H4|1Y|12|+0.26|-0.47..+0.98|1.6|n<100|
|opex_week_long@v1|GER40@H4|3Y|36|+0.07|-0.38..+0.52|1.1|n<100|
|opex_week_long@v1|NAS100@H4|10Y|120|+0.06|-0.15..+0.27|1.1|OPEN|
|opex_week_long@v1|US500@H4|5Y|60|+0.04|-0.27..+0.34|1.1|n<100|
|opex_week_long@v1|US500@H4|1Y|12|+0.03|-0.59..+0.65|1.1|n<100|
|opex_week_long@v1|NAS100@H4|5Y|60|-0.04|-0.35..+0.27|0.9|n<100|
|opex_week_long@v1|US500@H4|10Y|120|-0.05|-0.25..+0.15|0.9|OPEN|
|opex_week_long@v1|GER40@H4|5Y|60|-0.10|-0.41..+0.21|0.8|n<100|
|opex_week_long@v1|GER40@H4|10Y|119|-0.11|-0.31..+0.10|0.8|OPEN|
|opex_week_long@v1|GER40@H4|1Y|12|-0.52|-0.92..-0.12|0.2|n<100|
