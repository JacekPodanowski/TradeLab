# FAMILY index_tiny_gap_fade | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. At the cash-session open (09:30 New York) compare the session open with the previous day's close. If the gap is small ("tiny": |open - prev_close| < $gap_atr x ATR(14)) fade it: long a small gap down, short a small gap up. Enter at the first session bar; stop 1 ATR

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
|index_tiny_gap_fade@v1|NAS100@M5|1Y|30|+0.82|-0.47..+2.11|2.2|n<100|
|index_tiny_gap_fade@v1|NAS100@M5|3Y|91|+0.39|-0.32..+1.10|1.5|n<100|
|index_tiny_gap_fade@v1|NAS100@M5|5Y|172|+0.35|-0.17..+0.88|1.4|OPEN|
|index_tiny_gap_fade@v1|US500@M5|1Y|31|+0.34|-0.69..+1.38|1.4|n<100|
|index_tiny_gap_fade@v1|US500@M5|3Y|98|+0.25|-0.39..+0.89|1.3|n<100|
|index_tiny_gap_fade@v1|US500@M5|5Y|164|+0.21|-0.26..+0.69|1.3|OPEN|
|index_tiny_gap_fade@v1|NAS100@M5|10Y|321|-0.09|-0.40..+0.21|0.9|OPEN|
|index_tiny_gap_fade@v1|US500@M5|10Y|278|-0.13|-0.44..+0.17|0.9|OPEN|
