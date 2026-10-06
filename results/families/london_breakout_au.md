# FAMILY london_breakout_au | ADJUSTED | versions 1/10
[ADJUSTED: gold (XAUUSD)] Based on london_breakout@v1. Break of the 00:00-07:00 London range, entries allowed until the NY open, stop at the range middle, 2R target, flat by 20:00 London.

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
|london_breakout_au@v1|XAUUSD@M15|1Y|132|+0.04|-0.13..+0.20|1.1|OPEN|
|london_breakout_au@v1|XAUUSD@M5|1Y|59|+0.03|-0.23..+0.28|1.1|n<100|
|london_breakout_au@v1|XAUUSD@M15|3Y|364|+0.01|-0.09..+0.11|1.0|OPEN|
|london_breakout_au@v1|XAUUSD@M5|3Y|202|-0.01|-0.16..+0.13|1.0|OPEN|
|london_breakout_au@v1|XAUUSD@M15|5Y|641|-0.07|-0.15..0.00|0.9|OPEN|
|london_breakout_au@v1|XAUUSD@M15|10Y|1289|-0.07|-0.13..-0.02|0.9|AVOID|
|london_breakout_au@v1|XAUUSD@M5|10Y|837|-0.10|-0.17..-0.04|0.8|AVOID|
|london_breakout_au@v1|XAUUSD@M5|5Y|416|-0.13|-0.22..-0.03|0.8|AVOID|
