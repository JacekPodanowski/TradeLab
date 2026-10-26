# FAMILY btc_asia_drift_us_open | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD. H1 translation of the 5-minute Binance survivor AsiaDriftUsContinuation: measure the first eight UTC hours' drift ((close of 08:00 bar - open of 00:00 bar) / open); go long on the 13:00 bar when drift >= +asia_drift_min, EMA(fast) >= EMA(slow), close > EMA(fast) and RSI(1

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
|btc_asia_drift_us_open@v1|BTCUSD@H1|3Y|199|+0.04|-0.04..+0.13|1.2|OPEN|
|btc_asia_drift_us_open@v1|BTCUSD@H1|5Y|285|+0.03|-0.04..+0.09|1.1|OPEN|
|btc_asia_drift_us_open@v1|BTCUSD@H1|10Y|481|-0.01|-0.07..+0.04|1.0|OPEN|
|btc_asia_drift_us_open@v1|BTCUSD@H1|1Y|80|-0.02|-0.15..+0.11|0.9|n<100|
