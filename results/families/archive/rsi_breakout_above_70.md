# FAMILY rsi_breakout_above_70 | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Momentum continuation: enter long when RSI(14) crosses above 70, short when it crosses below 30; exit when RSI crosses back through 50 (or end of day). Source: CE Market Solutions strategy library (rsi-14-breakout-above-70), NQ/ES 15m 2024-2026, gross, no costs: NQ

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
|rsi_breakout_above_70@v1|NAS100@M15|5Y|967|+0.12|+0.05..+0.18|1.3|FAV|
|rsi_breakout_above_70@v1|NAS100@M15|3Y|576|+0.10|+0.01..+0.18|1.2|FAV|
|rsi_breakout_above_70@v1|NAS100@M15|1Y|192|+0.05|-0.08..+0.18|1.1|OPEN|
|rsi_breakout_above_70@v1|NAS100@M15|10Y|1946|+0.03|-0.01..+0.08|1.1|OPEN|
|rsi_breakout_above_70@v1|US500@M15|1Y|183|+0.02|-0.10..+0.14|1.1|OPEN|
|rsi_breakout_above_70@v1|US500@M15|5Y|947|+0.01|-0.05..+0.07|1.0|OPEN|
|rsi_breakout_above_70@v1|US500@M15|3Y|572|-0.02|-0.09..+0.06|1.0|OPEN|
|rsi_breakout_above_70@v1|US500@M15|10Y|1828|-0.06|-0.11..-0.02|0.9|AVOID|
