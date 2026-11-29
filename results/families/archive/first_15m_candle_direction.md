# FAMILY first_15m_candle_direction | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. At 09:45 ET, if the 09:30-09:45 candle is green go long, if red go short; hold to the close (15:59 ET). Source: CE Market Solutions strategy library (first-15-minute-candle-direction), NQ/ES session timeframe 2024-2026, gross, no costs: NQ 513 trades PF 1.25 net +8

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
|first_15m_candle_direction@v1|NAS100@M15|3Y|775|+0.08|+0.02..+0.14|1.2|FAV|
|first_15m_candle_direction@v1|NAS100@M15|5Y|1290|+0.07|+0.02..+0.12|1.2|FAV|
|first_15m_candle_direction@v1|NAS100@M15|1Y|258|+0.06|-0.04..+0.15|1.2|OPEN|
|first_15m_candle_direction@v1|NAS100@M15|10Y|2571|+0.03|-0.01..+0.06|1.1|OPEN|
|first_15m_candle_direction@v1|US500@M15|1Y|256|0.00|-0.10..+0.09|1.0|OPEN|
|first_15m_candle_direction@v1|US500@M15|5Y|1282|0.00|-0.05..+0.04|1.0|OPEN|
|first_15m_candle_direction@v1|US500@M15|3Y|768|-0.02|-0.08..+0.04|1.0|OPEN|
|first_15m_candle_direction@v1|US500@M15|10Y|2559|-0.06|-0.09..-0.03|0.9|AVOID|
