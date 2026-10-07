# FAMILY supertrend_ema200_trend | GENERAL | versions 1/10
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
|supertrend_ema200_trend@v1|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|5Y|104|+0.12|-0.04..+0.29|1.4|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H4|1Y|25|+0.12|-0.17..+0.40|1.5|n<100|
|supertrend_ema200_trend@v1|BTCUSD@H4|10Y|182|+0.12|-0.05..+0.28|1.3|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H1|3Y|267|+0.08|-0.05..+0.21|1.2|OPEN|
|supertrend_ema200_trend@v1|XAUUSD@H1|1Y|76|+0.08|-0.10..+0.26|1.3|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H1|3Y|236|+0.08|-0.03..+0.18|1.2|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H1|1Y|102|+0.06|-0.14..+0.26|1.2|OPEN|
|supertrend_ema200_trend@v1|XAUUSD@H4|10Y|216|+0.05|-0.06..+0.16|1.2|OPEN|
|supertrend_ema200_trend@v1|XAUUSD@H1|5Y|376|+0.05|-0.03..+0.12|1.1|OPEN|
|supertrend_ema200_trend@v1|XAUUSD@H1|10Y|713|+0.03|-0.03..+0.09|1.1|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H1|10Y|643|+0.02|-0.07..+0.11|1.1|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H4|5Y|118|+0.02|-0.12..+0.17|1.1|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H1|5Y|406|+0.01|-0.09..+0.11|1.0|OPEN|
|supertrend_ema200_trend@v1|BTCUSD@H4|3Y|79|-0.03|-0.20..+0.15|0.9|n<100|
