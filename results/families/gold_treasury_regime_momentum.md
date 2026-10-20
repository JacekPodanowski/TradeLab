# FAMILY gold_treasury_regime_momentum | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Monthly regime strategy from Dujava & Vojtko, "Cross-Asset Price-Based Regimes for Gold" (Quantpedia, 4 Jan 2026; SSRN 6042135). At each month start, compute the trailing 12-month return of gold and of long US Treasuries; if and only if both are strictly positive (joint S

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
|gold_treasury_regime_momentum@v1|XAUUSD@H4|3Y|5|+1.10|-0.64..+2.83|6.3|n<100|
|gold_treasury_regime_momentum@v1|XAUUSD@H4|5Y|5|+1.10|-0.64..+2.83|6.3|n<100|
|gold_treasury_regime_momentum@v1|XAUUSD@H4|1Y|4|+0.43|-0.99..+1.85|2.7|n<100|
|gold_treasury_regime_momentum@v1|XAUUSD@H4|10Y|15|+0.08|-1.14..+1.30|1.1|n<100|
