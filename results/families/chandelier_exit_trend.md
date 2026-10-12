# FAMILY chandelier_exit_trend | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, XAUUSD. Trend-following: enter on an EMA(fast) cross of EMA(slow); exit when the close falls below the Chandelier line (highest high of the lookback minus mult x ATR), i.e. the high-anchored ATR trailing exit, plus a wide ATR disaster stop. Source: stratbase.ai (BTC/USDT 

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
|chandelier_exit_trend@v1|XAUUSD@H4|5Y|42|+0.24|-0.09..+0.56|2.1|n<100|
|chandelier_exit_trend@v1|BTCUSD@H4|5Y|55|+0.24|-0.04..+0.52|1.9|n<100|
|chandelier_exit_trend@v1|XAUUSD@H4|3Y|25|+0.24|-0.28..+0.75|1.8|n<100|
|chandelier_exit_trend@v1|XAUUSD@H4|1Y|7|+0.23|-1.42..+1.88|1.4|n<100|
|chandelier_exit_trend@v1|BTCUSD@H4|3Y|35|+0.23|-0.05..+0.50|2.0|n<100|
|chandelier_exit_trend@v1|BTCUSD@H4|10Y|81|+0.13|-0.10..+0.37|1.4|n<100|
|chandelier_exit_trend@v1|XAUUSD@H4|10Y|89|+0.07|-0.12..+0.27|1.2|n<100|
|chandelier_exit_trend@v1|BTCUSD@H4|1Y|12|+0.04|-0.45..+0.53|1.1|n<100|
