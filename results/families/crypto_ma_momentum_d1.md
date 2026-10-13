# FAMILY crypto_ma_momentum_d1 | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD. Long-only moving-average trend on daily closes, traded on H4 with the daily MA read as context (D1 is not a trading timeframe here). Go long when the daily close rises above its n-day simple moving average; hold while the close stays above the MA and go flat on th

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
|crypto_ma_momentum_d1@v1|ETHUSD@H4|1Y|5|+1.41|-2.23..+5.06|6.7|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|10Y|72|+0.94|-0.65..+2.53|2.7|n<100|
|crypto_ma_momentum_d1@v1|ETHUSD@H4|3Y|27|+0.31|-0.40..+1.02|1.7|n<100|
|crypto_ma_momentum_d1@v1|ETHUSD@H4|10Y|66|+0.30|-0.83..+1.44|1.4|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|3Y|32|+0.25|-0.40..+0.91|1.5|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|5Y|50|+0.12|-0.32..+0.57|1.3|n<100|
|crypto_ma_momentum_d1@v1|ETHUSD@H4|5Y|45|+0.12|-0.31..+0.56|1.3|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|1Y|12|-0.23|-0.85..+0.39|0.6|n<100|
