# FAMILY rsi_trend_pullback | GENERAL | versions 2/10
[GENERAL] Works on: EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100, GER40. Long only. v1 (above the EMA 200, RSI(14) back above 45 after a dip, a 2 ATR stop) and one change: the source's exit when RSI(14) falls below 40, which v1 wrote as exit: and so never ran.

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
|rsi_trend_pullback@v2|XAUUSD@H1|1Y|77|+0.34|-0.06..+0.74|1.6|n<100|
|rsi_trend_pullback@v1|XAUUSD@H1|1Y|63|+0.34|-0.16..+0.83|1.5|n<100|
|rsi_trend_pullback@v2|XAUUSD@H1|3Y|233|+0.28|+0.05..+0.52|1.5|FAV|
|rsi_trend_pullback@v1|XAUUSD@H1|5Y|278|+0.26|+0.02..+0.49|1.4|FAV|
|rsi_trend_pullback@v1|GER40@H1|3Y|155|+0.19|-0.14..+0.51|1.2|OPEN|
|rsi_trend_pullback@v2|XAUUSD@H1|5Y|380|+0.18|+0.01..+0.35|1.3|FAV|
|rsi_trend_pullback@v1|XAUUSD@H4|1Y|32|+0.15|-0.25..+0.55|1.3|n<100|
|rsi_trend_pullback@v2|GER40@H1|3Y|206|+0.15|-0.09..+0.38|1.2|OPEN|
|rsi_trend_pullback@v2|XAUUSD@H4|1Y|40|+0.12|-0.23..+0.47|1.3|n<100|
|rsi_trend_pullback@v2|NAS100@H4|3Y|97|+0.12|-0.11..+0.35|1.2|n<100|
|rsi_trend_pullback@v1|NAS100@H4|3Y|93|+0.11|-0.13..+0.34|1.2|n<100|
|rsi_trend_pullback@v2|XAUUSD@H4|10Y|243|+0.09|-0.04..+0.23|1.2|OPEN|
|rsi_trend_pullback@v1|XAUUSD@H4|10Y|225|+0.09|-0.06..+0.23|1.2|OPEN|
|rsi_trend_pullback@v2|USDJPY@H1|5Y|418|+0.08|-0.07..+0.23|1.1|OPEN|
|rsi_trend_pullback@v1|USDJPY@H4|3Y|81|+0.08|-0.16..+0.32|1.2|n<100|
|rsi_trend_pullback@v1|GER40@H1|5Y|268|+0.07|-0.16..+0.29|1.1|OPEN|
|rsi_trend_pullback@v2|GER40@H1|1Y|75|+0.05|-0.32..+0.42|1.1|n<100|
|rsi_trend_pullback@v2|USDJPY@H1|3Y|257|+0.05|-0.13..+0.23|1.1|OPEN|
|rsi_trend_pullback@v2|USDJPY@H4|3Y|87|+0.04|-0.19..+0.27|1.1|n<100|
(+76 more → data/backtests.csv)
