# FAMILY pgo_breakout_f | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD. From formation pgo_breakout, the Lab's recipe for a real edge whose 1-ATR trade failed (formations/to_strategy.py).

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
|pgo_breakout_f@v1|BTCUSD@H4|5Y|98|+0.39|+0.15..+0.63|1.8|n<100|
|pgo_breakout_f@v1|NAS100@H4|3Y|59|+0.32|0.00..+0.65|1.6|n<100|
|pgo_breakout_f@v1|BTCUSD@H4|10Y|173|+0.29|+0.11..+0.47|1.5|FAV|
|pgo_breakout_f@v1|NAS100@H4|5Y|96|+0.26|+0.01..+0.50|1.5|n<100|
|pgo_breakout_f@v1|BTCUSD@H4|3Y|63|+0.21|-0.09..+0.51|1.4|n<100|
|pgo_breakout_f@v1|USDJPY@H4|10Y|166|+0.08|-0.10..+0.26|1.1|OPEN|
|pgo_breakout_f@v1|XAUUSD@H4|10Y|163|+0.08|-0.10..+0.26|1.1|OPEN|
|pgo_breakout_f@v1|BTCUSD@H4|1Y|20|+0.06|-0.49..+0.61|1.1|n<100|
|pgo_breakout_f@v1|NAS100@H4|10Y|191|+0.05|-0.12..+0.21|1.1|OPEN|
|pgo_breakout_f@v1|USDJPY@H4|5Y|93|+0.02|-0.23..+0.26|1.0|n<100|
|pgo_breakout_f@v1|XAUUSD@H4|5Y|95|-0.01|-0.25..+0.23|1.0|n<100|
|pgo_breakout_f@v1|EURUSD@H4|10Y|138|-0.04|-0.22..+0.15|0.9|OPEN|
|pgo_breakout_f@v1|USDJPY@H4|3Y|52|-0.06|-0.38..+0.27|0.9|n<100|
|pgo_breakout_f@v1|XAUUSD@H4|3Y|60|-0.16|-0.44..+0.13|0.8|n<100|
|pgo_breakout_f@v1|EURUSD@H4|5Y|77|-0.17|-0.41..+0.08|0.8|n<100|
|pgo_breakout_f@v1|EURUSD@H4|3Y|41|-0.19|-0.54..+0.15|0.7|n<100|
|pgo_breakout_f@v1|EURUSD@H4|1Y|13|-0.27|-0.86..+0.33|0.6|n<100|
|pgo_breakout_f@v1|NAS100@H4|1Y|15|-0.30|-0.89..+0.29|0.6|n<100|
|pgo_breakout_f@v1|XAUUSD@H4|1Y|27|-0.31|-0.72..+0.10|0.6|n<100|
|pgo_breakout_f@v1|USDJPY@H4|1Y|18|-0.51|-1.03..0.00|0.4|n<100|
