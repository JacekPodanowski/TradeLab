# FAMILY london_breakout_au | ADJUSTED | versions 1/10
[ADJUSTED: gold (XAUUSD)] Based on london_breakout@v1. Break of the 00:00-07:00 London range, entries allowed until the NY open, stop at the range middle, 2R target, flat by 20:00 London.

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|london_breakout_au@v1|XAUUSD@M15|1Y|137|+0.04|-0.15..+0.24|1.1|OPEN|
|london_breakout_au@v1|XAUUSD@M15|3Y|366|+0.02|-0.10..+0.14|1.0|OPEN|
|london_breakout_au@v1|XAUUSD@M5|1Y|64|+0.01|-0.29..+0.31|1.0|n<100|
|london_breakout_au@v1|XAUUSD@M5|3Y|206|-0.02|-0.19..+0.15|1.0|OPEN|
|london_breakout_au@v1|XAUUSD@M15|5Y|647|-0.07|-0.16..+0.02|0.9|OPEN|
|london_breakout_au@v1|XAUUSD@M15|10Y|1291|-0.08|-0.14..-0.01|0.9|AVOID|
