# FAMILY supertrend_ema200_trend | GENERAL | versions 2/10
[GENERAL] Works on: BTCUSD, XAUUSD. On H1 and H4, go long when the Supertrend (10, 3) flips up while the close is above the EMA 200 (short: the mirror); no target, the trade is held until the Supertrend flips back, with a wide 5-ATR safety stop. Source: "Bitcoin SuperFlip" (TradingView, open source,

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
|supertrend_ema200_trend@v5|XAUUSD@H4|1Y|7|+1.34|-0.85..+3.52|4.5|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H4|1Y|20|+0.93|+0.04..+1.83|4.2|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|3Y|75|+0.46|+0.04..+0.87|1.9|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H4|3Y|57|+0.42|+0.02..+0.83|2.1|n<100|
|supertrend_ema200_trend@v5|XAUUSD@H1|1Y|33|+0.39|-0.08..+0.85|2.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|1Y|27|+0.38|-0.48..+1.25|1.7|n<100|
|supertrend_ema200_trend@v5|XAUUSD@H4|3Y|33|+0.38|-0.18..+0.95|1.8|n<100|
|supertrend_ema200_trend@v5|XAUUSD@H1|3Y|88|+0.36|+0.08..+0.64|1.9|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|5Y|118|+0.33|+0.03..+0.62|1.7|FAV|
|supertrend_ema200_trend@v1|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H1|3Y|154|+0.30|+0.08..+0.53|1.7|FAV|
|supertrend_ema200_trend@v5|BTCUSD@H4|10Y|128|+0.28|-0.06..+0.63|1.5|OPEN|
|supertrend_ema200_trend@v5|BTCUSD@H4|1Y|17|+0.28|-0.34..+0.90|1.7|n<100|
|supertrend_ema200_trend@v4|BTCUSD@H1|1Y|72|+0.26|-0.15..+0.67|1.5|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H1|1Y|52|+0.26|-0.12..+0.63|1.6|n<100|
(+60 more → data/backtests.csv)
