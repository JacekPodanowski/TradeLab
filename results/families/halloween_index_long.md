# FAMILY halloween_index_long | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40. Long NAS100, US500, GER40 from the first November bar to the last April bar, flat May to October. Source: Bouman and Jacobsen 2002, Sell in May; ATR(H4) stop is ours (the source has none).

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
|halloween_index_long@v1|GER40@H4|3Y|5|+0.73|-1.40..+2.85|2.4|n<100|
|halloween_index_long@v1|NAS100@H4|3Y|6|+0.47|-0.84..+1.79|2.1|n<100|
|halloween_index_long@v1|GER40@H4|5Y|9|+0.39|-0.72..+1.50|1.8|n<100|
|halloween_index_long@v1|US500@H4|3Y|6|+0.27|-1.17..+1.72|1.5|n<100|
|halloween_index_long@v1|NAS100@H4|5Y|9|+0.09|-0.82..+1.00|1.2|n<100|
|halloween_index_long@v1|GER40@H4|10Y|20|+0.02|-0.58..+0.61|1.0|n<100|
|halloween_index_long@v1|US500@H4|5Y|9|0.00|-0.99..+0.99|1.0|n<100|
|halloween_index_long@v1|NAS100@H4|1Y|4|-0.10|-1.69..+1.48|0.8|n<100|
|halloween_index_long@v1|NAS100@H4|10Y|16|-0.13|-0.77..+0.50|0.8|n<100|
|halloween_index_long@v1|US500@H4|1Y|4|-0.17|-1.76..+1.42|0.7|n<100|
|halloween_index_long@v1|US500@H4|10Y|18|-0.25|-0.83..+0.33|0.7|n<100|
|halloween_index_long@v1|GER40@H4|1Y|4|-0.35|-1.52..+0.81|0.4|n<100|
