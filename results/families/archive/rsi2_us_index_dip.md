# FAMILY rsi2_us_index_dip | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100. Revisits rsi2_index_cfd_dip with Krueger's exact rules.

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
|rsi2_us_index_dip@v1|US500@M1|1Y|13|+0.13|+0.04..+0.21|11.1|n<100|
|rsi2_us_index_dip@v1|US500@M1|3Y|40|+0.10|+0.05..+0.15|5.6|n<100|
|rsi2_us_index_dip@v1|NAS100@M1|3Y|38|+0.09|+0.05..+0.14|6.0|n<100|
|rsi2_us_index_dip@v1|US500@M1|5Y|59|+0.08|+0.04..+0.13|3.4|n<100|
|rsi2_us_index_dip@v1|NAS100@M1|5Y|55|+0.08|+0.03..+0.12|3.2|n<100|
|rsi2_us_index_dip@v1|NAS100@M1|1Y|13|+0.07|0.00..+0.13|7.0|n<100|
|rsi2_us_index_dip@v1|US500@M1|10Y|104|0.00|-0.06..+0.06|1.0|OPEN|
|rsi2_us_index_dip@v1|NAS100@M1|10Y|94|0.00|-0.06..+0.06|1.0|n<100|
