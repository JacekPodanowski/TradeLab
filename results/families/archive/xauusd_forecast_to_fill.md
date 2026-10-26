# FAMILY xauusd_forecast_to_fill | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long-only gold trend/momentum regime from Singha, Aguilera-Toste and Lahiri (arXiv 2511.08571): smooth price, take the z-score of the smoothed slope, clip it to [-3, 3], map to a 0-1 trend score, blend 60% trend score with 40% (50-day momentum > 0), and enter when p_bull 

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
|xauusd_forecast_to_fill@v1|XAUUSD@H4|1Y|123|+0.19|+0.02..+0.37|1.6|FAV|
|xauusd_forecast_to_fill@v1|XAUUSD@H4|3Y|318|+0.14|+0.03..+0.25|1.4|FAV|
|xauusd_forecast_to_fill@v1|XAUUSD@H4|5Y|454|+0.09|0.00..+0.17|1.2|OPEN|
|xauusd_forecast_to_fill@v1|XAUUSD@H4|10Y|835|+0.04|-0.03..+0.10|1.1|OPEN|
