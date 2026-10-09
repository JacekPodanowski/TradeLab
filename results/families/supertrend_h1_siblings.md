# FAMILY supertrend_h1_siblings | GENERAL | versions 1/10
[GENERAL] Works on: XAGUSD, ETHUSD. supertrend_ema200_trend@v2's rule, unchanged, on H1 on the two symbols closest to the ones it works on: long when the H1 Supertrend (10, 3) flips up with the close above the EMA 200 and the H4 Supertrend pointing up (short: the mirror), held until the H1 Supertren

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
|supertrend_h1_siblings@v1|ETHUSD@H1|1Y|68|+0.11|-0.15..+0.38|1.3|n<100|
|supertrend_h1_siblings@v1|XAGUSD@H1|1Y|50|+0.09|-0.13..+0.30|1.3|n<100|
|supertrend_h1_siblings@v1|XAGUSD@H1|3Y|150|+0.01|-0.12..+0.14|1.0|OPEN|
|supertrend_h1_siblings@v1|ETHUSD@H1|5Y|294|+0.01|-0.10..+0.11|1.0|OPEN|
|supertrend_h1_siblings@v1|ETHUSD@H1|3Y|189|-0.03|-0.16..+0.10|0.9|OPEN|
|supertrend_h1_siblings@v1|ETHUSD@H1|10Y|460|-0.06|-0.16..+0.04|0.9|OPEN|
|supertrend_h1_siblings@v1|XAGUSD@H1|5Y|268|-0.06|-0.15..+0.02|0.8|OPEN|
|supertrend_h1_siblings@v1|XAGUSD@H1|10Y|493|-0.08|-0.15..-0.01|0.8|AVOID|
