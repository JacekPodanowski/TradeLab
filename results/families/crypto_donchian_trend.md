# FAMILY crypto_donchian_trend | GENERAL | versions 4/10
[GENERAL] Works on: BTCUSD, ETHUSD H4. v2 (long on a close above the 20-day Donchian high, out below the channel middle, a 4 ATR stop, 30 days at most) and one change: its mirror short (a close below the 20-day low, out above the middle), only while the 12-month return is below 0 (365 daily bars: cr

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
|crypto_donchian_trend@v2|ETHUSD@H4|5Y|34|+0.75|+0.04..+1.46|2.6|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|1Y|9|+0.73|-1.25..+2.72|2.0|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|10Y|64|+0.68|+0.01..+1.36|1.9|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|3Y|24|+0.67|-0.51..+1.86|2.0|n<100|
|crypto_donchian_trend@v2|BTCUSD@H4|10Y|68|+0.59|-0.01..+1.19|1.9|n<100|
|crypto_donchian_trend@v2|ETHUSD@H4|3Y|23|+0.59|-0.35..+1.53|2.1|n<100|
|crypto_donchian_trend@v4|ETHUSD@H4|3Y|28|+0.56|-0.25..+1.37|2.1|n<100|
|crypto_donchian_trend@v1|BTCUSD@H4|5Y|37|+0.54|-0.30..+1.39|1.8|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|10Y|55|+0.54|-0.11..+1.19|1.7|n<100|
|crypto_donchian_trend@v4|BTCUSD@H4|3Y|29|+0.52|-0.35..+1.38|2.0|n<100|
|crypto_donchian_trend@v4|ETHUSD@H4|5Y|48|+0.50|-0.04..+1.04|2.0|n<100|
|crypto_donchian_trend@v2|BTCUSD@H4|3Y|27|+0.49|-0.42..+1.40|1.9|n<100|
|crypto_donchian_trend@v2|ETHUSD@H4|10Y|58|+0.48|-0.01..+0.97|1.9|n<100|
|crypto_donchian_trend@v4|BTCUSD@H4|10Y|84|+0.42|-0.08..+0.92|1.6|n<100|
|crypto_donchian_trend@v3|ETHUSD@H4|5Y|52|+0.41|-0.23..+1.05|1.6|n<100|
|crypto_donchian_trend@v2|ETHUSD@H4|1Y|10|+0.38|-0.90..+1.65|1.6|n<100|
|crypto_donchian_trend@v4|ETHUSD@H4|1Y|10|+0.38|-0.90..+1.65|1.6|n<100|
|crypto_donchian_trend@v2|BTCUSD@H4|5Y|41|+0.36|-0.33..+1.06|1.6|n<100|
(+12 more → data/backtests.csv)
