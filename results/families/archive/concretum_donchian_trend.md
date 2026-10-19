# FAMILY concretum_donchian_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD. Long-only daily Donchian trend, traded on H4 with the daily channel read as context (D1 is not a trading timeframe here). Enter when the daily close reaches the n-day highest close (Donchian upper band); hold until the first daily close below the trailing stop, wh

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
|concretum_donchian_trend@v1|BTCUSD@H4|10Y|20|+3.50|-1.09..+8.09|4.8|n<100|
|concretum_donchian_trend@v1|ETHUSD@H4|1Y|2|+2.86|-18.52..+24.24|11.8|n<100|
|concretum_donchian_trend@v1|ETHUSD@H4|10Y|21|+2.15|-2.37..+6.67|3.2|n<100|
|concretum_donchian_trend@v1|BTCUSD@H4|3Y|8|+1.27|-0.83..+3.38|3.3|n<100|
|concretum_donchian_trend@v1|ETHUSD@H4|3Y|8|+1.02|-0.78..+2.81|2.9|n<100|
|concretum_donchian_trend@v1|BTCUSD@H4|5Y|13|+0.38|-0.96..+1.72|1.5|n<100|
|concretum_donchian_trend@v1|ETHUSD@H4|5Y|16|+0.05|-0.86..+0.97|1.1|n<100|
|concretum_donchian_trend@v1|BTCUSD@H4|1Y|4|-0.58|-1.74..+0.58|0.3|n<100|
