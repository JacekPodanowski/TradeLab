# FAMILY concretum_donchian_trend_wide | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XRPUSD, SOLUSD, XMRUSD, XAUUSD, XAGUSD, NAS100, US500, GER40, UK100, JP225. Long-only daily Donchian trend, traded on H4 with the daily channel read as context (D1 is not a trading timeframe here). Enter when the daily close reaches the n-day highest close (Donchi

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
|concretum_donchian_trend_wide@v1|XAGUSD@H4|1Y|1|+37.89|-|-|n<100|
|concretum_donchian_trend_wide@v1|XAUUSD@H4|1Y|3|+8.27|-16.33..+32.87|24.8|n<100|
|concretum_donchian_trend_wide@v1|XAUUSD@H4|3Y|10|+3.69|-1.40..+8.78|6.2|n<100|
|concretum_donchian_trend_wide@v1|XAGUSD@H4|3Y|9|+3.54|-4.46..+11.55|5.1|n<100|
|concretum_donchian_trend_wide@v1|BTCUSD@H4|10Y|20|+3.50|-1.09..+8.09|4.8|n<100|
|concretum_donchian_trend_wide@v1|JP225@H4|1Y|3|+3.24|-9.65..+16.13|5.1|n<100|
|concretum_donchian_trend_wide@v1|ETHUSD@H4|1Y|2|+2.86|-18.52..+24.24|11.8|n<100|
|concretum_donchian_trend_wide@v1|ETHUSD@H4|10Y|21|+2.15|-2.37..+6.67|3.2|n<100|
|concretum_donchian_trend_wide@v1|XAGUSD@H4|5Y|14|+1.98|-2.93..+6.88|3.3|n<100|
|concretum_donchian_trend_wide@v1|XRPUSD@H4|3Y|7|+1.85|-3.20..+6.91|3.7|n<100|
|concretum_donchian_trend_wide@v1|SOLUSD@H4|3Y|9|+1.74|-2.87..+6.36|3.3|n<100|
|concretum_donchian_trend_wide@v1|UK100@H4|1Y|3|+1.60|-2.54..+5.73|5.1|n<100|
|concretum_donchian_trend_wide@v1|XAUUSD@H4|5Y|19|+1.58|-1.06..+4.23|2.9|n<100|
|concretum_donchian_trend_wide@v1|SOLUSD@H4|10Y|10|+1.45|-2.66..+5.55|2.8|n<100|
|concretum_donchian_trend_wide@v1|SOLUSD@H4|5Y|10|+1.45|-2.66..+5.55|2.8|n<100|
|concretum_donchian_trend_wide@v1|BTCUSD@H4|3Y|8|+1.27|-0.83..+3.38|3.3|n<100|
|concretum_donchian_trend_wide@v1|JP225@H4|3Y|11|+1.13|-1.21..+3.47|2.4|n<100|
|concretum_donchian_trend_wide@v1|ETHUSD@H4|3Y|8|+1.02|-0.78..+2.81|2.9|n<100|
|concretum_donchian_trend_wide@v1|XAUUSD@H4|10Y|33|+0.85|-0.70..+2.40|2.0|n<100|
|concretum_donchian_trend_wide@v1|XAGUSD@H4|10Y|27|+0.82|-1.65..+3.29|2.0|n<100|
(+28 more → data/backtests.csv)
