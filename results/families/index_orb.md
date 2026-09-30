# FAMILY index_orb | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US30. After the first 5-minute bar of the New York cash session, enter in the direction of that bar (bullish -> long, bearish -> short). Stop beyond the opposite end of the bar, target 10R, otherwise exit at the close. Based on Zarattini, Barbon & Aziz (2023).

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
|index_orb@v1|NAS100@M5|10Y|1681|+0.16|+0.05..+0.27|1.2|FAV|
|index_orb@v1|NAS100@M5|5Y|871|+0.14|0.00..+0.29|1.2|OPEN|
|index_orb@v1|NAS100@M5|3Y|512|+0.12|-0.07..+0.30|1.2|OPEN|
|index_orb@v1|NAS100@M5|1Y|169|+0.06|-0.23..+0.36|1.1|OPEN|
