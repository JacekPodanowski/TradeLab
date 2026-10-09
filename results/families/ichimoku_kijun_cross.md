# FAMILY ichimoku_kijun_cross | GENERAL | versions 1/10
[GENERAL] Works on: USDJPY. Long on close crossing above the 26-bar midpoint (Kijun-sen), short on the cross below, exit on the opposite cross; ATR stop is a risk wrapper. Source: formiq.jp Ichimoku settings study.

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
|ichimoku_kijun_cross@v1|USDJPY@H1|5Y|677|+0.05|-0.04..+0.14|1.1|OPEN|
|ichimoku_kijun_cross@v1|USDJPY@H1|3Y|405|+0.04|-0.08..+0.15|1.1|OPEN|
|ichimoku_kijun_cross@v1|USDJPY@H1|10Y|1374|-0.01|-0.07..+0.05|1.0|OPEN|
|ichimoku_kijun_cross@v1|USDJPY@H1|1Y|134|-0.02|-0.21..+0.17|1.0|OPEN|
