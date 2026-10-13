# FAMILY three_down_close_50sma | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Long only. Buy after three consecutive daily down closes while the close is above the 50-day average; hold a fixed five sessions and exit. 3-ATR emergency stop. Source: KruegerAlgorithms, https://kruegeralgorithms.com/en/research/swing-patterns-daily-weekly-after-c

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
|three_down_close_50sma@v1|US500@H4|1Y|6|+0.45|-0.17..+1.08|3.7|n<100|
|three_down_close_50sma@v1|US500@H4|5Y|32|+0.29|-0.01..+0.58|2.0|n<100|
|three_down_close_50sma@v1|US500@H4|3Y|20|+0.28|-0.03..+0.58|2.2|n<100|
|three_down_close_50sma@v1|NAS100@H4|3Y|21|+0.24|-0.11..+0.59|1.8|n<100|
|three_down_close_50sma@v1|NAS100@H4|5Y|38|+0.20|-0.09..+0.49|1.5|n<100|
|three_down_close_50sma@v1|US500@H4|10Y|67|+0.08|-0.12..+0.28|1.2|n<100|
|three_down_close_50sma@v1|NAS100@H4|10Y|69|+0.01|-0.18..+0.20|1.0|n<100|
|three_down_close_50sma@v1|NAS100@H4|1Y|5|-0.39|-1.21..+0.42|0.4|n<100|
