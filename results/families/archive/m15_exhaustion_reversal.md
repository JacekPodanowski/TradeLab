# FAMILY m15_exhaustion_reversal | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, XAUUSD. After 4 same-direction M15 bars, a low-range "churn" bar (body below 0.3 ATR) that sets no new extreme signals exhaustion; take the opposite side on the next bar open. Source stop is the signal-window extreme plus a small buffer (approximated here by an ATR stop);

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
|m15_exhaustion_reversal@v1|XAUUSD@M15|1Y|1|+0.80|-|-|n<100|
|m15_exhaustion_reversal@v1|XAUUSD@M15|10Y|11|+0.25|-0.22..+0.72|1.9|n<100|
|m15_exhaustion_reversal@v1|XAUUSD@M15|3Y|7|-0.01|-0.75..+0.72|1.0|n<100|
|m15_exhaustion_reversal@v1|XAUUSD@M15|5Y|7|-0.01|-0.75..+0.72|1.0|n<100|
|m15_exhaustion_reversal@v1|EURUSD@M15|10Y|6|-0.09|-0.98..+0.79|0.8|n<100|
|m15_exhaustion_reversal@v1|EURUSD@M15|5Y|3|-0.43|-2.35..+1.49|0.4|n<100|
