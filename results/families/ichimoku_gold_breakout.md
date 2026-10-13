# FAMILY ichimoku_gold_breakout | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long only, H1. Trend filter: close above the Ichimoku cloud (senkou B midpoint and the tenkan/kijun midpoint, both read 26 bars back) and above the Kijun. Entry: a close above the previous day's high. Stop and target = ATR multiples; flat before the weekend. Source: David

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
|ichimoku_gold_breakout@v1|XAUUSD@H1|1Y|116|+0.24|+0.02..+0.45|1.4|FAV|
|ichimoku_gold_breakout@v1|XAUUSD@H1|3Y|347|+0.15|+0.03..+0.28|1.3|FAV|
|ichimoku_gold_breakout@v1|XAUUSD@H1|5Y|547|+0.06|-0.04..+0.15|1.1|OPEN|
|ichimoku_gold_breakout@v1|XAUUSD@H1|10Y|1050|+0.04|-0.03..+0.11|1.1|OPEN|
