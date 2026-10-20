# FAMILY ger40_h1_dual_ma_long_trend | GENERAL | versions 2/10
[GENERAL] Works on: GER40 H1. Long only. v6 (long at the 17:00 Berlin H1 close above SMA 185 and SMA 16, a 67-point stop and 260-point target, held up to a day) and one change: no entry while GER40's 12-month (252-day) return is negative.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|ger40_h1_dual_ma_long_trend@v6|★|3|33|+0.60|-6.68..+7.87|1.8|-2.3|-|n<100|
|ger40_h1_dual_ma_long_trend@v7|◆|2|0|-1.14|-1.17..-1.11|0.0|-2.3|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|ger40_h1_dual_ma_long_trend@v6|GER40@H1|3|+0.60|-6.68..+7.87|n<100|
|ger40_h1_dual_ma_long_trend@v7|GER40@H1|2|-1.14|-1.17..-1.11|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|ger40_h1_dual_ma_long_trend@v6|SL|2|-1.13|
|ger40_h1_dual_ma_long_trend@v6|TP|1|+4.04|
|ger40_h1_dual_ma_long_trend@v7|SL|2|-1.14|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|ger40_h1_dual_ma_long_trend@v6|3|+0.60|+0.54|+0.54|+2.98|+2.68|+2.68|
|ger40_h1_dual_ma_long_trend@v7|2|-1.14|-1.01|-1.01|+0.01|0.00|0.00|

![equity](../charts/ger40_h1_dual_ma_long_trend_equity.svg) ![hours](../charts/ger40_h1_dual_ma_long_trend_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|ger40_h1_dual_ma_long_trend@v5|GER40@H1|3Y|241|+0.32|+0.15..+0.48|1.6|FAV|
|ger40_h1_dual_ma_long_trend@v6|GER40@H1|3Y|283|+0.31|+0.16..+0.46|1.7|FAV|
|ger40_h1_dual_ma_long_trend@v7|GER40@H1|3Y|283|+0.31|+0.16..+0.46|1.7|FAV|
|ger40_h1_dual_ma_long_trend@v7|GER40@H1|5Y|300|+0.28|+0.14..+0.43|1.6|FAV|
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|3Y|283|+0.26|+0.12..+0.39|1.6|FAV|
|ger40_h1_dual_ma_long_trend@v6|GER40@H1|1Y|89|+0.25|-0.05..+0.55|1.4|n<100|
|ger40_h1_dual_ma_long_trend@v7|GER40@H1|1Y|89|+0.25|-0.05..+0.55|1.4|n<100|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|3Y|283|+0.25|+0.12..+0.38|1.6|FAV|
|ger40_h1_dual_ma_long_trend@v5|GER40@H1|1Y|83|+0.21|-0.08..+0.50|1.4|n<100|
|ger40_h1_dual_ma_long_trend@v6|GER40@H1|5Y|477|+0.19|+0.08..+0.30|1.4|FAV|
|ger40_h1_dual_ma_long_trend@v4|GER40@H1|3Y|173|+0.19|+0.02..+0.35|1.4|FAV|
|ger40_h1_dual_ma_long_trend@v5|GER40@H1|5Y|405|+0.18|+0.06..+0.30|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v3|GER40@H1|1Y|89|+0.17|-0.07..+0.41|1.4|n<100|
|ger40_h1_dual_ma_long_trend@v3|GER40@H1|3Y|283|+0.17|+0.06..+0.28|1.5|FAV|
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|1Y|89|+0.15|-0.11..+0.42|1.3|n<100|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|5Y|477|+0.15|+0.05..+0.25|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v1|GER40@H1|5Y|477|+0.15|+0.05..+0.25|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v7|GER40@H1|10Y|642|+0.14|+0.06..+0.23|1.3|FAV|
|ger40_h1_dual_ma_long_trend@v2|GER40@H1|1Y|89|+0.13|-0.10..+0.36|1.3|n<100|
|ger40_h1_dual_ma_long_trend@v6|GER40@H1|10Y|950|+0.13|+0.06..+0.20|1.3|FAV|
(+8 more → data/backtests.csv)
