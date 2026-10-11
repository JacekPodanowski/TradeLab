# FAMILY supertrend_ema200_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, XAUUSD. v4 (a Supertrend (10, 3) flip on H1 and H4 with the close beyond the EMA 200 and the H4 Supertrend agreeing, held until the flip back, a 3-ATR stop), and one change: the EMA 200 must also slope the trade's way over the last 24 bars (long: above its value 24 bars a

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
|supertrend_ema200_trend@v6|XAUUSD@H4|1Y|12|+1.33|+0.16..+2.50|9.5|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H4|1Y|20|+0.93|+0.04..+1.83|4.2|n<100|
|supertrend_ema200_trend@v6|XAUUSD@H4|3Y|38|+0.57|+0.07..+1.07|2.5|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|3Y|75|+0.46|+0.04..+0.87|1.9|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H4|3Y|57|+0.42|+0.02..+0.83|2.1|n<100|
|supertrend_ema200_trend@v5|XAUUSD@H1|1Y|33|+0.39|-0.08..+0.85|2.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|1Y|27|+0.38|-0.48..+1.25|1.7|n<100|
|supertrend_ema200_trend@v5|XAUUSD@H4|3Y|33|+0.38|-0.18..+0.95|1.8|n<100|
|supertrend_ema200_trend@v6|XAUUSD@H1|3Y|127|+0.38|+0.13..+0.62|1.9|FAV|
|supertrend_ema200_trend@v6|BTCUSD@H1|1Y|58|+0.38|-0.12..+0.87|1.8|n<100|
|supertrend_ema200_trend@v5|XAUUSD@H1|3Y|88|+0.36|+0.08..+0.64|1.9|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|5Y|118|+0.33|+0.03..+0.62|1.7|FAV|
|supertrend_ema200_trend@v6|BTCUSD@H4|1Y|17|+0.32|-0.34..+0.99|1.8|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
(+76 more → data/backtests.csv)
