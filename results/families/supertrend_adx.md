# FAMILY supertrend_adx | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, NAS100, XAUUSD, XTIUSD. Enter when Supertrend flips direction and ADX shows a trend. Initial stop at the Supertrend line, which then trails the position; exit on the opposite flip. Holds up to 48 hours.

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|supertrend_adx@v1|NAS100@M15|3Y|384|+0.12|+0.03..+0.20|1.5|FAV|
|supertrend_adx@v1|NAS100@M15|1Y|119|+0.09|-0.06..+0.24|1.4|OPEN|
|supertrend_adx@v1|NAS100@M15|5Y|641|+0.06|0.00..+0.13|1.2|OPEN|
|supertrend_adx@v1|BTCUSD@M15|1Y|347|+0.04|-0.09..+0.18|1.1|OPEN|
|supertrend_adx@v1|NAS100@H1|1Y|53|+0.04|-0.08..+0.15|1.3|n<100|
|supertrend_adx@v1|NAS100@H1|5Y|262|+0.03|-0.03..+0.09|1.2|OPEN|
|supertrend_adx@v1|BTCUSD@M15|3Y|861|+0.03|-0.06..+0.11|1.1|OPEN|
|supertrend_adx@v1|NAS100@M30|5Y|439|+0.02|-0.04..+0.09|1.1|OPEN|
|supertrend_adx@v1|NAS100@H1|3Y|152|+0.02|-0.06..+0.09|1.1|OPEN|
|supertrend_adx@v1|NAS100@M30|3Y|274|+0.02|-0.06..+0.09|1.1|OPEN|
|supertrend_adx@v1|NAS100@M30|1Y|92|+0.02|-0.10..+0.13|1.1|n<100|
|supertrend_adx@v1|BTCUSD@M15|5Y|1309|+0.01|-0.05..+0.08|1.0|OPEN|
|supertrend_adx@v1|XTIUSD@M30|1Y|144|+0.01|-0.19..+0.22|1.0|OPEN|
|supertrend_adx@v1|NAS100@M15|10Y|1281|+0.01|-0.04..+0.06|1.0|OPEN|
|supertrend_adx@v1|NAS100@M30|10Y|843|+0.01|-0.04..+0.05|1.0|OPEN|
|supertrend_adx@v1|NAS100@H1|10Y|517|-0.01|-0.05..+0.03|1.0|OPEN|
|supertrend_adx@v1|XTIUSD@M30|3Y|462|-0.02|-0.12..+0.08|0.9|OPEN|
|supertrend_adx@v1|XAUUSD@M30|3Y|362|-0.03|-0.14..+0.07|0.9|OPEN|
|supertrend_adx@v1|XAUUSD@M15|1Y|207|-0.04|-0.18..+0.10|0.9|OPEN|
|supertrend_adx@v1|XAUUSD@M30|1Y|115|-0.05|-0.21..+0.10|0.8|OPEN|
(+11 more → data/backtests.csv)
