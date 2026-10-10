# FAMILY santa_claus_index_long | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40. Long NAS100, US500 and GER40 from the fifth-to-last weekday of December to the 3rd of January. Source: Hirsch Santa Claus rally. About 10 trades a symbol in 10Y: a screen, not a proof.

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
|santa_claus_index_long@v1|GER40@H4|1Y|1|+1.20|-|-|n<100|
|santa_claus_index_long@v1|GER40@H4|5Y|5|+0.48|-0.10..+1.06|6.9|n<100|
|santa_claus_index_long@v1|GER40@H4|3Y|3|+0.42|-0.94..+1.78|4.1|n<100|
|santa_claus_index_long@v1|GER40@H4|10Y|10|+0.34|-0.04..+0.71|3.2|n<100|
|santa_claus_index_long@v1|US500@H4|10Y|10|+0.12|-0.17..+0.42|2.0|n<100|
|santa_claus_index_long@v1|NAS100@H4|10Y|10|+0.06|-0.34..+0.47|1.3|n<100|
|santa_claus_index_long@v1|US500@H4|1Y|1|0.00|-|0.0|n<100|
|santa_claus_index_long@v1|NAS100@H4|1Y|1|-0.12|-|0.0|n<100|
|santa_claus_index_long@v1|US500@H4|5Y|5|-0.24|-0.48..0.00|0.0|n<100|
|santa_claus_index_long@v1|US500@H4|3Y|3|-0.28|-0.73..+0.16|0.0|n<100|
|santa_claus_index_long@v1|NAS100@H4|3Y|3|-0.48|-1.33..+0.37|0.0|n<100|
|santa_claus_index_long@v1|NAS100@H4|5Y|5|-0.50|-0.94..-0.05|0.0|n<100|
