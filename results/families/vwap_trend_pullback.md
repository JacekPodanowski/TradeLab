# FAMILY vwap_trend_pullback | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD (crypto majors). 4H only. Trend filter EMA(100) - longs only above it, shorts only below. Entry: price pulls back and touches the daily VWAP, then closes back in the trend direction. Stop fixed at entry +/- 2.0 x ATR(14), never trailed. Exit on a close back through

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
|vwap_trend_pullback@v1|ETHUSD@H4|5Y|404|+0.19|+0.02..+0.36|1.5|FAV|
|vwap_trend_pullback@v1|BTCUSD@H4|5Y|381|+0.19|-0.01..+0.39|1.5|OPEN|
|vwap_trend_pullback@v1|ETHUSD@H4|3Y|267|+0.17|-0.04..+0.38|1.5|OPEN|
|vwap_trend_pullback@v1|BTCUSD@H4|3Y|251|+0.17|-0.05..+0.39|1.5|OPEN|
|vwap_trend_pullback@v1|ETHUSD@H4|1Y|110|+0.12|-0.24..+0.48|1.3|OPEN|
|vwap_trend_pullback@v1|BTCUSD@H4|10Y|635|+0.11|-0.05..+0.27|1.2|OPEN|
|vwap_trend_pullback@v1|BTCUSD@H4|1Y|97|+0.10|-0.22..+0.42|1.3|n<100|
|vwap_trend_pullback@v1|ETHUSD@H4|10Y|647|+0.04|-0.10..+0.17|1.1|OPEN|
