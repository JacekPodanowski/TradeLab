# FAMILY ger40_orb | GENERAL | versions 1/10
[GENERAL] Works on: GER40. index_orb's rule at the Xetra open: after the first 5-minute bar of the Frankfurt cash session (09:00-09:05 Berlin), enter in its direction, stop beyond its other end, target 10R, out at 17:25 (Xetra closes at 17:30). Hypothesis (Inventor, 2026-10-07): index_orb's edge (NA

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
|ger40_orb@v1|GER40@M5|1Y|164|+0.19|-0.14..+0.51|1.2|OPEN|
|ger40_orb@v1|GER40@M5|3Y|472|+0.03|-0.14..+0.21|1.0|OPEN|
|ger40_orb@v1|GER40@M5|5Y|785|-0.02|-0.15..+0.11|1.0|OPEN|
|ger40_orb@v1|GER40@M5|10Y|1522|-0.02|-0.11..+0.07|1.0|OPEN|
