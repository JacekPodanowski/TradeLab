# FAMILY ger40_h1_dual_ma_long_trend | GENERAL | versions 2/10
[GENERAL] Works on: GER40 H1. Long only. v6 (long at the 17:00 Berlin H1 close above SMA 185 and SMA 16, a 67-point stop and 260-point target, held up to a day) and one change: no entry while GER40's 12-month (252-day) return is negative.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|ger40_h1_dual_ma_long_trend@v6|★|17|41|+0.77|-0.21..+1.75|2.1|-6.3|-|n<100|
|ger40_h1_dual_ma_long_trend@v7|◆|16|38|+0.57|-0.48..+1.62|1.8|-6.3|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|ger40_h1_dual_ma_long_trend@v6|GER40@H1|17|+0.77|-0.21..+1.75|n<100|
|ger40_h1_dual_ma_long_trend@v7|GER40@H1|16|+0.57|-0.48..+1.62|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|ger40_h1_dual_ma_long_trend@v6|OFFLINE_TP|1|+4.14|
|ger40_h1_dual_ma_long_trend@v6|SL|10|-1.16|
|ger40_h1_dual_ma_long_trend@v6|TIME|2|+2.01|
|ger40_h1_dual_ma_long_trend@v6|TP|4|+4.12|
|ger40_h1_dual_ma_long_trend@v7|OFFLINE_TP|1|+4.22|
|ger40_h1_dual_ma_long_trend@v7|SL|10|-1.16|
|ger40_h1_dual_ma_long_trend@v7|TIME|2|+2.04|
|ger40_h1_dual_ma_long_trend@v7|TP|3|+4.13|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|ger40_h1_dual_ma_long_trend@v6|17|+0.77|+0.40|+0.75|+2.46|+2.25|+2.24|
|ger40_h1_dual_ma_long_trend@v7|16|+0.57|+0.20|+0.57|+2.39|+2.16|+2.18|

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
