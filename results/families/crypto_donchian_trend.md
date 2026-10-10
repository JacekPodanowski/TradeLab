# FAMILY crypto_donchian_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD. Long-only. Buy when the close crosses above the n-day Donchian upper band; hold until the close falls below the Donchian mid line (the paper's ratcheting trailing stop). Zarattini, Pagani & Barbon (2025) "Catching Crypto Trends", SSRN 5209907: a 10bp-cost backtest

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
|crypto_donchian_trend@v1|ETHUSD@H4|5Y|32|+0.97|+0.09..+1.85|2.7|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|3Y|21|+0.82|-0.35..+1.99|2.4|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|1Y|9|+0.73|-1.25..+2.72|2.0|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|10Y|64|+0.68|+0.01..+1.36|1.9|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|3Y|24|+0.67|-0.51..+1.86|2.0|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|5Y|37|+0.54|-0.30..+1.39|1.8|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|10Y|55|+0.54|-0.11..+1.19|1.7|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|1Y|7|+0.16|-1.72..+2.03|1.2|n<100|
