# FAMILY btc_night_drift | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD. Padysak & Vojtko (SSRN 4081000): BTC returns concentrate around 22:00-24:00 UTC (Sharpe 1.58 gross 2015-2021, costs not stated, may have faded). Long at 22:00 UTC, flat at 23:45. An every-day time effect: the formation study can't test it (its baseline is the same hour), 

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
|btc_night_drift@v1|BTCUSD@M15|3Y|734|-0.02|-0.05..+0.01|0.9|OPEN|
|btc_night_drift@v1|BTCUSD@M15|1Y|260|-0.03|-0.08..+0.02|0.8|OPEN|
