# FAMILY rsi_trend_pullback | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100, GER40. Long-only trend-pullback. Price above its 200-period EMA; RSI(14) dips below 45 and then crosses back above 45, enter at the close; exit when RSI(14) falls back below 40. Source: arxum.com, "RSI Divergence Strategy: The High Win Rate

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
|rsi_trend_pullback@v1|XAUUSD@H1|3Y|173|+0.35|+0.05..+0.66|1.5|FAV|
|rsi_trend_pullback@v1|XAUUSD@H1|1Y|63|+0.34|-0.16..+0.83|1.5|n<100|
|rsi_trend_pullback@v1|XAUUSD@H1|5Y|278|+0.26|+0.02..+0.49|1.4|FAV|
|rsi_trend_pullback@v1|GER40@H1|3Y|155|+0.19|-0.14..+0.51|1.2|OPEN|
|rsi_trend_pullback@v1|XAUUSD@H4|1Y|32|+0.15|-0.25..+0.55|1.3|n<100|
|rsi_trend_pullback@v1|NAS100@H4|3Y|93|+0.11|-0.13..+0.34|1.2|n<100|
|rsi_trend_pullback@v1|XAUUSD@H4|10Y|225|+0.09|-0.06..+0.23|1.2|OPEN|
|rsi_trend_pullback@v1|USDJPY@H4|3Y|81|+0.08|-0.16..+0.32|1.2|n<100|
|rsi_trend_pullback@v1|GER40@H1|5Y|268|+0.07|-0.16..+0.29|1.1|OPEN|
|rsi_trend_pullback@v1|GBPUSD@H4|1Y|28|+0.04|-0.42..+0.50|1.1|n<100|
|rsi_trend_pullback@v1|GBPUSD@H1|3Y|153|+0.04|-0.26..+0.33|1.0|OPEN|
|rsi_trend_pullback@v1|XAUUSD@H1|10Y|547|+0.04|-0.12..+0.19|1.0|OPEN|
|rsi_trend_pullback@v1|NAS100@H4|5Y|136|+0.03|-0.16..+0.22|1.1|OPEN|
|rsi_trend_pullback@v1|USDJPY@H4|10Y|209|+0.03|-0.13..+0.18|1.0|OPEN|
|rsi_trend_pullback@v1|GBPUSD@H1|10Y|515|+0.02|-0.14..+0.17|1.0|OPEN|
|rsi_trend_pullback@v1|USDJPY@H4|5Y|137|+0.02|-0.16..+0.20|1.0|OPEN|
|rsi_trend_pullback@v1|USDJPY@H1|5Y|300|+0.02|-0.19..+0.22|1.0|OPEN|
|rsi_trend_pullback@v1|NAS100@H1|1Y|64|+0.01|-0.37..+0.40|1.0|n<100|
|rsi_trend_pullback@v1|USDJPY@H4|1Y|30|+0.01|-0.37..+0.40|1.0|n<100|
|rsi_trend_pullback@v1|XAUUSD@H4|3Y|81|+0.01|-0.22..+0.25|1.0|n<100|
(+28 more → data/backtests.csv)
