# FAMILY crypto_multi_lookback_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD. Long while at least 3 of the 4 daily lookback returns (20/60/120/250 days, read as D1 context ROC) are positive; exit when the vote drops below 3. No short side in the source. Source: creditcomebackclub/crypto-trend-research, locked OOS snapshot 2018-01 to 2026-09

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
|crypto_multi_lookback_trend@v1|ETHUSD@H4|1Y|9|+0.25|-0.74..+1.24|2.0|n<100|
|crypto_multi_lookback_trend@v1|BTCUSD@H4|3Y|33|+0.22|-0.18..+0.61|2.0|n<100|
|crypto_multi_lookback_trend@v1|BTCUSD@H4|10Y|93|+0.12|-0.09..+0.33|1.5|n<100|
|crypto_multi_lookback_trend@v1|ETHUSD@H4|3Y|32|+0.06|-0.22..+0.34|1.3|n<100|
|crypto_multi_lookback_trend@v1|BTCUSD@H4|5Y|59|+0.05|-0.18..+0.27|1.2|n<100|
|crypto_multi_lookback_trend@v1|ETHUSD@H4|10Y|78|+0.01|-0.19..+0.21|1.0|n<100|
|crypto_multi_lookback_trend@v1|ETHUSD@H4|5Y|47|-0.02|-0.21..+0.18|0.9|n<100|
|crypto_multi_lookback_trend@v1|BTCUSD@H4|1Y|11|-0.06|-0.37..+0.25|0.7|n<100|
