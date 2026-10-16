# FAMILY orb_dynamic_range | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500 (M1, US session). Opening range 09:30-09:44 NY; signal 09:45-10:59 NY on the first close above orb_high (long) or below orb_low (short); 1 trade/day; entry at the open of the next bar (1-minute entry delay); stop = orb_size * orb_ratio, target = risk * rr; same-cand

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
|orb_dynamic_range@v1|NAS100@M1|1Y|253|+0.11|-0.02..+0.24|1.2|OPEN|
|orb_dynamic_range@v1|NAS100@M1|5Y|1272|+0.10|+0.04..+0.16|1.2|FAV|
|orb_dynamic_range@v1|NAS100@M1|3Y|762|+0.09|+0.01..+0.16|1.2|FAV|
|orb_dynamic_range@v1|NAS100@M1|10Y|2517|+0.01|-0.03..+0.05|1.0|OPEN|
|orb_dynamic_range@v1|US500@M1|5Y|1271|0.00|-0.06..+0.06|1.0|OPEN|
|orb_dynamic_range@v1|US500@M1|3Y|763|-0.01|-0.09..+0.07|1.0|OPEN|
|orb_dynamic_range@v1|US500@M1|1Y|257|-0.07|-0.20..+0.07|0.9|OPEN|
|orb_dynamic_range@v1|US500@M1|10Y|2530|-0.10|-0.14..-0.06|0.8|AVOID|
