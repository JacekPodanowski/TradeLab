# FAMILY three_red_vol_reversion | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Long-only daily mean reversion, written on H4 with D1 context (source: daily bars). Entry: when the last 3 completed daily candles are red (close < open), buy at the first H4 bar of the new day (the source fills at the next daily open). Daily candles are read throu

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
|three_red_vol_reversion@v1|US500@H4|1Y|4|+0.43|-0.72..+1.57|2.7|n<100|
|three_red_vol_reversion@v1|NAS100@H4|3Y|22|+0.41|+0.08..+0.74|2.5|n<100|
|three_red_vol_reversion@v1|NAS100@H4|5Y|35|+0.33|+0.06..+0.59|2.0|n<100|
|three_red_vol_reversion@v1|US500@H4|3Y|17|+0.23|-0.18..+0.63|1.6|n<100|
|three_red_vol_reversion@v1|NAS100@H4|10Y|55|+0.20|-0.02..+0.41|1.5|n<100|
|three_red_vol_reversion@v1|US500@H4|5Y|33|+0.18|-0.10..+0.46|1.5|n<100|
|three_red_vol_reversion@v1|US500@H4|10Y|59|-0.01|-0.22..+0.20|1.0|n<100|
|three_red_vol_reversion@v1|NAS100@H4|1Y|6|-0.35|-1.19..+0.49|0.5|n<100|
