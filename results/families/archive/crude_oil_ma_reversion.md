# FAMILY crude_oil_ma_reversion | GENERAL | versions 1/10
[GENERAL] Works on: XTIUSD. Mean-reversion on WTI: buy when price is more than 5% below its 20-day moving average, hold until price recovers above the 20-day MA. Source: JavierLuqueGarcia/Crude-oil-Backtest (11.5y WTI, +74.5 pct-pts over 59 trades vs +35.5% buy-and-hold; costs ignored in source).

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
|crude_oil_ma_reversion@v1|XTIUSD@H4|1Y|9|+0.66|-0.20..+1.52|2.9|n<100|
|crude_oil_ma_reversion@v1|XTIUSD@H4|3Y|38|+0.28|-0.08..+0.64|1.6|n<100|
|crude_oil_ma_reversion@v1|XTIUSD@H4|5Y|70|+0.12|-0.13..+0.36|1.2|n<100|
|crude_oil_ma_reversion@v1|XTIUSD@H4|10Y|119|-0.02|-0.20..+0.17|1.0|OPEN|
