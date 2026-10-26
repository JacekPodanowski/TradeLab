# FAMILY xauusd_cme_reopen_drift | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long-only session drift: buy gold at the reopen of the CME daily maintenance break, hold a fixed time, then flatten. CME metals halt 17:00-18:00 ET, so the entry window here is 18:00-18:30 America/New_York (a US-DST timezone, which the source insists on so the trigger doe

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
|xauusd_cme_reopen_drift@v1|XAUUSD@M15|1Y|205|+0.06|0.00..+0.11|1.4|FAV|
|xauusd_cme_reopen_drift@v1|XAUUSD@M15|3Y|609|+0.02|0.00..+0.04|1.2|OPEN|
|xauusd_cme_reopen_drift@v1|XAUUSD@M15|5Y|1020|-0.01|-0.03..0.00|0.9|OPEN|
|xauusd_cme_reopen_drift@v1|XAUUSD@M15|10Y|2046|-0.03|-0.05..-0.02|0.7|AVOID|
