# FAMILY supertrend_h4_diversified | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40, XTIUSD, XAGUSD, ETHUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD. supertrend_ema200_trend's rule, unchanged, on H4 only, on these 11 symbols it has never seen. Long when the Supertrend (10, 3) flips up with the close above the EMA 200 (short: the mirror), held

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
|supertrend_h4_diversified@v1|XAGUSD@H4|1Y|15|+0.76|-0.02..+1.55|4.2|n<100|
|supertrend_h4_diversified@v1|XAGUSD@H4|3Y|49|+0.20|-0.09..+0.49|1.6|n<100|
|supertrend_h4_diversified@v1|USDJPY@H4|3Y|63|+0.17|0.00..+0.34|1.8|n<100|
|supertrend_h4_diversified@v1|ETHUSD@H4|1Y|25|+0.15|-0.29..+0.59|1.4|n<100|
|supertrend_h4_diversified@v1|USDJPY@H4|5Y|111|+0.12|-0.03..+0.27|1.5|OPEN|
|supertrend_h4_diversified@v1|USDCAD@H4|1Y|17|+0.11|-0.22..+0.45|1.5|n<100|
|supertrend_h4_diversified@v1|ETHUSD@H4|10Y|186|+0.09|-0.06..+0.25|1.3|OPEN|
|supertrend_h4_diversified@v1|ETHUSD@H4|5Y|123|+0.09|-0.08..+0.26|1.3|OPEN|
|supertrend_h4_diversified@v1|GBPUSD@H4|5Y|115|+0.08|-0.05..+0.22|1.3|OPEN|
|supertrend_h4_diversified@v1|USDJPY@H4|1Y|20|+0.06|-0.15..+0.27|1.3|n<100|
|supertrend_h4_diversified@v1|XAGUSD@H4|5Y|87|+0.05|-0.13..+0.24|1.2|n<100|
|supertrend_h4_diversified@v1|ETHUSD@H4|3Y|81|+0.04|-0.17..+0.25|1.1|n<100|
|supertrend_h4_diversified@v1|GBPUSD@H4|3Y|72|+0.03|-0.14..+0.20|1.1|n<100|
|supertrend_h4_diversified@v1|XTIUSD@H4|10Y|204|+0.01|-0.08..+0.11|1.0|OPEN|
|supertrend_h4_diversified@v1|GBPUSD@H4|10Y|237|+0.01|-0.08..+0.10|1.0|OPEN|
|supertrend_h4_diversified@v1|USDJPY@H4|10Y|213|0.00|-0.10..+0.09|1.0|OPEN|
|supertrend_h4_diversified@v1|XTIUSD@H4|1Y|32|-0.01|-0.37..+0.35|1.0|n<100|
|supertrend_h4_diversified@v1|XTIUSD@H4|5Y|129|-0.01|-0.13..+0.10|0.9|OPEN|
|supertrend_h4_diversified@v1|US500@H4|5Y|115|-0.01|-0.12..+0.09|0.9|OPEN|
|supertrend_h4_diversified@v1|XAGUSD@H4|10Y|178|-0.02|-0.13..+0.10|1.0|OPEN|
(+24 more → data/backtests.csv)
