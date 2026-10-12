# FAMILY ger40_h1_dual_ma_long_trend | GENERAL | versions 3/10
[GENERAL] Works on: GER40 H1. Long only. v1 (above SMA 185 and SMA 16 at the 17:00 Berlin close, 67-point stop, 185-point target) and one change: a trade still open 17 hours after entry (10:00 Berlin the next day, an hour after the Xetra open) closes at market, instead of being held up to a day.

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
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|3Y|283|+0.26|+0.12..+0.39|1.6|FAV|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|3Y|283|+0.25|+0.12..+0.38|1.6|FAV|
|ger40_h1_dual_ma_long_trend@v3|GER40@H1|1Y|89|+0.17|-0.07..+0.41|1.4|n<100|
|ger40_h1_dual_ma_long_trend@v3|GER40@H1|3Y|283|+0.17|+0.06..+0.28|1.5|FAV|
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|1Y|89|+0.15|-0.11..+0.42|1.3|n<100|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|5Y|477|+0.15|+0.05..+0.25|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|5Y|477|+0.15|+0.05..+0.25|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|1Y|89|+0.13|-0.10..+0.36|1.3|n<100|
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|10Y|950|+0.11|+0.04..+0.17|1.2|FAV|
|ger40_h1_dual_ma_long_trend@v3|GER40@H1|5Y|477|+0.10|+0.02..+0.18|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v3|GER40@H1|10Y|950|+0.08|+0.03..+0.14|1.2|FAV|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|10Y|950|+0.08|+0.01..+0.15|1.2|FAV|
