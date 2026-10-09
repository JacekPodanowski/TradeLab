# FAMILY us500_orb | GENERAL | versions 1/10
[GENERAL] Works on: US500. index_orb's rule, unchanged, on the S&P 500: after the first 5-minute bar of the New York cash session, enter in its direction, stop beyond its other end, target 10R, out at 15:55. Hypothesis (Inventor, 2026-10-07): index_orb is our one proven edge (NAS100 +0.15R a trade o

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
|us500_orb@v1|US500@M5|5Y|784|-0.03|-0.16..+0.09|1.0|OPEN|
|us500_orb@v1|US500@M5|10Y|1504|-0.08|-0.17..+0.01|0.9|OPEN|
|us500_orb@v1|US500@M5|3Y|469|-0.11|-0.26..+0.05|0.9|OPEN|
|us500_orb@v1|US500@M5|1Y|151|-0.12|-0.35..+0.12|0.8|OPEN|
