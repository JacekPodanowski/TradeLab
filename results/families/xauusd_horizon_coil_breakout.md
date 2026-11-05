# FAMILY xauusd_horizon_coil_breakout | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. H4 swing: measure the 5-day range and only act when compressed to <= 1.2 x ATR(14, daily). Bracket the box with stop orders; enter on a close beyond the box edge, invalidation at the opposite edge (capped at 1.5 ATR). Half closes at 2R, remainder trails 2.5 daily ATR. Sou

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
|xauusd_horizon_coil_breakout@v1|XAUUSD@H4|1Y|6|+0.69|-0.10..+1.49|5.1|n<100|
|xauusd_horizon_coil_breakout@v1|XAUUSD@H4|3Y|10|+0.43|-0.19..+1.05|2.4|n<100|
|xauusd_horizon_coil_breakout@v1|XAUUSD@H4|10Y|31|+0.21|-0.27..+0.68|1.4|n<100|
|xauusd_horizon_coil_breakout@v1|XAUUSD@H4|5Y|17|+0.02|-0.46..+0.50|1.0|n<100|
