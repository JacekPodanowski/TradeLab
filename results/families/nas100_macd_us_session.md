# FAMILY nas100_macd_us_session | GENERAL | versions 1/10
[GENERAL] Works on: NAS100. MACD(12,26,9) histogram zero-line crossovers on NQ100 H1, taken only inside the main US session 14:00-20:00 UTC. Long on a negative-to-positive histogram cross, short on a positive-to-negative cross; stop 2.5 x ATR(14), target 1.2R, time exit after 48 bars. Source: Marcel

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
|nas100_macd_us_session@v1|NAS100@H1|5Y|613|+0.06|0.00..+0.12|1.1|OPEN|
|nas100_macd_us_session@v1|NAS100@H1|3Y|371|+0.04|-0.04..+0.12|1.1|OPEN|
|nas100_macd_us_session@v1|NAS100@H1|10Y|1207|-0.03|-0.08..+0.01|0.9|OPEN|
|nas100_macd_us_session@v1|NAS100@H1|1Y|125|-0.08|-0.22..+0.06|0.8|OPEN|
