# FAMILY band_ibs_daily_reversion | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500 (QQQ/SPY proxies). Revisits the failed intraday ibs_reversion line, but on daily bars: the trigger needs a close under the lower band (10-day high - band_mult x 25-day avg range) AND IBS below ibs_max; exit is a close above the previous day's high. Source: quantitat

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
|band_ibs_daily_reversion@v1|US500@H4|1Y|14|+0.12|-0.09..+0.33|2.2|n<100|
|band_ibs_daily_reversion@v1|NAS100@H4|1Y|13|+0.12|-0.09..+0.32|2.4|n<100|
|band_ibs_daily_reversion@v1|NAS100@H4|3Y|41|+0.07|-0.02..+0.15|1.8|n<100|
|band_ibs_daily_reversion@v1|US500@H4|3Y|41|+0.06|-0.05..+0.17|1.5|n<100|
|band_ibs_daily_reversion@v1|NAS100@H4|5Y|82|+0.06|+0.01..+0.11|1.8|n<100|
|band_ibs_daily_reversion@v1|NAS100@H4|10Y|152|+0.06|+0.02..+0.10|1.7|FAV|
|band_ibs_daily_reversion@v1|US500@H4|5Y|77|+0.05|-0.02..+0.12|1.5|n<100|
|band_ibs_daily_reversion@v1|US500@H4|10Y|137|+0.01|-0.04..+0.06|1.1|OPEN|
