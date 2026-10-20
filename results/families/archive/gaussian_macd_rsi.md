# FAMILY gaussian_macd_rsi | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Momentum entry: go long when MACD crosses above its zero line while RSI is above 50; go short on the mirror. Exit when MACD crosses its signal line. The source uses a Gaussian-smoothed MACD ("Gaussian MACD RSI v2", pjmauldin, TradingView script DIIm7sn0); the Gaussian fil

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
|gaussian_macd_rsi@v1|XAUUSD@H4|1Y|39|+0.19|-0.04..+0.43|1.7|n<100|
|gaussian_macd_rsi@v1|XAUUSD@H4|3Y|123|+0.05|-0.09..+0.20|1.1|OPEN|
|gaussian_macd_rsi@v1|XAUUSD@H4|10Y|455|-0.01|-0.08..+0.07|1.0|OPEN|
|gaussian_macd_rsi@v1|XAUUSD@H4|5Y|222|-0.02|-0.13..+0.09|1.0|OPEN|
