# FAMILY liquidity_sweep_mtf_xauusd | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. M1-triggered liquidity sweep: a candle wicks >=40 pips beyond the prior N-bar extreme then closes back inside, in the reversal direction; SL 3 pips beyond the sweep wick, TP via RR. Extracted from glitchX-Harshit/liquidity-sweep-reversal-bot (Python sweep_detector.py; MIN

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
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|1Y|29|-1.36|-1.51..-1.21|0.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|3Y|32|-1.38|-1.51..-1.24|0.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|5Y|32|-1.38|-1.51..-1.24|0.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|10Y|35|-1.40|-1.53..-1.27|0.0|n<100|
