# FAMILY macd_sma200_cross | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100, GER40. Long when the MACD line crosses above its signal while price is above the 200-day SMA; short when it crosses below while price is below. Stop 2 ATR, target 3 ATR, five-day time stop. Source: Gerald Appel, "Technical Analysis: Power Tools for Active Investors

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
|macd_sma200_cross@v1|NAS100@H4|5Y|255|+0.05|-0.06..+0.17|1.1|OPEN|
|macd_sma200_cross@v1|NAS100@H4|10Y|475|+0.05|-0.04..+0.13|1.1|OPEN|
|macd_sma200_cross@v1|NAS100@H4|3Y|152|+0.04|-0.11..+0.19|1.1|OPEN|
|macd_sma200_cross@v1|GER40@H4|3Y|152|+0.04|-0.11..+0.18|1.1|OPEN|
|macd_sma200_cross@v1|GER40@H4|5Y|263|-0.01|-0.12..+0.10|1.0|OPEN|
|macd_sma200_cross@v1|GER40@H4|10Y|472|-0.02|-0.10..+0.07|1.0|OPEN|
|macd_sma200_cross@v1|NAS100@H4|1Y|51|-0.02|-0.29..+0.24|1.0|n<100|
|macd_sma200_cross@v1|US500@H4|3Y|159|-0.07|-0.21..+0.07|0.9|OPEN|
|macd_sma200_cross@v1|US500@H4|5Y|261|-0.08|-0.19..+0.03|0.9|OPEN|
|macd_sma200_cross@v1|US500@H4|10Y|479|-0.09|-0.17..-0.01|0.8|AVOID|
|macd_sma200_cross@v1|GER40@H4|1Y|51|-0.11|-0.35..+0.13|0.8|n<100|
|macd_sma200_cross@v1|US500@H4|1Y|51|-0.12|-0.38..+0.14|0.8|n<100|
