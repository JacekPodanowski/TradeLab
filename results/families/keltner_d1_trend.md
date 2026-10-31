# FAMILY keltner_d1_trend | GENERAL | versions 7/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, GER40, US500, XAGUSD, ETHUSD, USDJPY H4 with D1 context. Long only. v2 (1.5-ATR band, out below the daily mid-line) and one change: the stop 1.0 daily ATR under the entry close instead of at the mid-line (about 1.5 ATR under it); the mid-line exit stays.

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
|keltner_d1_trend@v7|XAGUSD@H4|1Y|5|+8.28|-3.73..+20.29|22.5|n<100|
|keltner_d1_trend@v2|XAGUSD@H4|1Y|4|+6.85|-3.18..+16.87|46.6|n<100|
|keltner_d1_trend@v5|XAGUSD@H4|1Y|4|+6.42|-4.06..+16.89|43.7|n<100|
|keltner_d1_trend@v6|XAGUSD@H4|1Y|3|+3.61|-1.39..+8.61|-|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v4|XAGUSD@H4|1Y|4|+3.27|-1.79..+8.33|16.5|n<100|
|keltner_d1_trend@v5|XAGUSD@H4|3Y|13|+1.79|-0.94..+4.51|6.5|n<100|
|keltner_d1_trend@v5|XAGUSD@H4|5Y|14|+1.68|-0.83..+4.20|6.6|n<100|
|keltner_d1_trend@v2|XAGUSD@H4|3Y|18|+1.41|-0.53..+3.36|4.8|n<100|
|keltner_d1_trend@v7|XAUUSD@H4|1Y|10|+1.38|-1.47..+4.24|3.3|n<100|
|keltner_d1_trend@v7|XAGUSD@H4|3Y|25|+1.34|-0.85..+3.53|3.0|n<100|
|keltner_d1_trend@v3|XAGUSD@H4|3Y|11|+1.10|-0.52..+2.72|4.6|n<100|
|keltner_d1_trend@v4|XAGUSD@H4|3Y|11|+1.10|-0.52..+2.72|4.6|n<100|
|keltner_d1_trend@v4|BTCUSD@H4|3Y|16|+0.99|-0.09..+2.08|4.0|n<100|
|keltner_d1_trend@v7|BTCUSD@H4|10Y|70|+0.99|+0.19..+1.80|2.4|n<100|
|keltner_d1_trend@v3|BTCUSD@H4|3Y|15|+0.88|-0.26..+2.02|3.5|n<100|
|keltner_d1_trend@v7|BTCUSD@H4|5Y|43|+0.87|-0.17..+1.91|2.3|n<100|
|keltner_d1_trend@v7|BTCUSD@H4|3Y|30|+0.85|-0.50..+2.20|2.2|n<100|
|keltner_d1_trend@v1|XAGUSD@H4|3Y|15|+0.84|-0.36..+2.05|3.5|n<100|
(+204 more → data/backtests.csv)
