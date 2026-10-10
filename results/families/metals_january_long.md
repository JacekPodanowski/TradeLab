# FAMILY metals_january_long | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, XAGUSD. Long XAUUSD and XAGUSD from the first January bar to the last. Source: EV Trade Labs and preciousmetalprices.com monthly seasonality. 23 Januaries, 12 months x 4 pairs screened (borderline after correction); wide ATR(H4) stop is ours, the source has none.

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
|metals_january_long@v1|XAUUSD@H4|1Y|1|+1.41|-|-|n<100|
|metals_january_long@v1|XAUUSD@H4|3Y|3|+0.79|-1.33..+2.90|4.6|n<100|
|metals_january_long@v1|XAGUSD@H4|1Y|1|+0.61|-|-|n<100|
|metals_january_long@v1|XAUUSD@H4|5Y|5|+0.41|-0.65..+1.47|2.5|n<100|
|metals_january_long@v1|XAUUSD@H4|10Y|11|+0.41|-0.12..+0.93|2.7|n<100|
|metals_january_long@v1|XAGUSD@H4|3Y|4|+0.09|-0.90..+1.09|1.3|n<100|
|metals_january_long@v1|XAGUSD@H4|10Y|12|-0.13|-0.53..+0.26|0.7|n<100|
|metals_january_long@v1|XAGUSD@H4|5Y|6|-0.21|-0.88..+0.45|0.5|n<100|
