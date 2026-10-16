# FAMILY crypto_weekend_monday_continuation_f | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD. From formation crypto_weekend_monday_continuation, the Lab's recipe for a formation whose interval is above 0 but not yet confirmed (formations/to_strategy.py).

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
|crypto_weekend_monday_continuation_f@v1|BTCUSD@H4|3Y|88|+0.19|+0.03..+0.35|1.5|n<100|
|crypto_weekend_monday_continuation_f@v1|BTCUSD@H4|1Y|32|+0.17|-0.11..+0.46|1.5|n<100|
|crypto_weekend_monday_continuation_f@v1|BTCUSD@H4|5Y|156|+0.16|+0.04..+0.28|1.4|FAV|
|crypto_weekend_monday_continuation_f@v1|ETHUSD@H4|1Y|22|+0.09|-0.27..+0.45|1.2|n<100|
|crypto_weekend_monday_continuation_f@v1|BTCUSD@H4|10Y|291|0.00|-0.09..+0.09|1.0|OPEN|
|crypto_weekend_monday_continuation_f@v1|ETHUSD@H4|5Y|158|-0.02|-0.15..+0.11|1.0|OPEN|
|crypto_weekend_monday_continuation_f@v1|ETHUSD@H4|3Y|87|-0.05|-0.22..+0.12|0.9|n<100|
|crypto_weekend_monday_continuation_f@v1|ETHUSD@H4|10Y|283|-0.13|-0.22..-0.04|0.8|AVOID|
