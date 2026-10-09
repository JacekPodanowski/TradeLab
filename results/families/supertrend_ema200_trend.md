# FAMILY supertrend_ema200_trend | GENERAL | versions 2/10
[GENERAL] Works on: BTCUSD, XAUUSD. On H1 and H4, go long when the Supertrend (10, 3) flips up while the close is above the EMA 200 and the H4 Supertrend points up (short: the mirror); no target, the trade is held until the H4 Supertrend flips back, with a wide 5-ATR safety stop. Source: "Bitcoin Su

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
|supertrend_ema200_trend@v1|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|3Y|75|+0.45|+0.03..+0.87|1.9|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|1Y|27|+0.38|-0.48..+1.25|1.7|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|5Y|118|+0.32|+0.03..+0.62|1.6|FAV|
|supertrend_ema200_trend@v1|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H1|3Y|154|+0.16|+0.02..+0.30|1.5|FAV|
|supertrend_ema200_trend@v3|XAUUSD@H1|10Y|244|+0.14|-0.04..+0.33|1.3|OPEN|
|supertrend_ema200_trend@v2|XAUUSD@H1|1Y|52|+0.12|-0.11..+0.36|1.4|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|5Y|104|+0.12|-0.04..+0.29|1.4|OPEN|
|supertrend_ema200_trend@v2|XAUUSD@H4|5Y|104|+0.12|-0.04..+0.29|1.4|OPEN|
|supertrend_ema200_trend@v3|XAUUSD@H4|5Y|104|+0.12|-0.04..+0.29|1.4|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H4|1Y|25|+0.12|-0.17..+0.40|1.5|n<100|
|supertrend_ema200_trend@v2|BTCUSD@H4|1Y|25|+0.12|-0.17..+0.40|1.5|n<100|
|supertrend_ema200_trend@v3|BTCUSD@H4|1Y|25|+0.12|-0.17..+0.40|1.5|n<100|
|supertrend_ema200_trend@v1|BTCUSD@H4|10Y|182|+0.12|-0.05..+0.28|1.3|OPEN|
|supertrend_ema200_trend@v2|BTCUSD@H4|10Y|182|+0.12|-0.05..+0.28|1.3|OPEN|
(+28 more → data/backtests.csv)
