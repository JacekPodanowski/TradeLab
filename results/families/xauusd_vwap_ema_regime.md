# FAMILY xauusd_vwap_ema_regime | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD M15. 200-EMA sets the side (long above, short below); session VWAP must agree (close above for longs, below for shorts). Entry: prior bar pulled back to the 50-EMA (low <= EMA50 for longs) and the current bar closes back through it in the trade direction (rejection). Initi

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
|xauusd_vwap_ema_regime@v1|XAUUSD@M15|1Y|378|+0.21|-0.10..+0.52|1.2|OPEN|
|xauusd_vwap_ema_regime@v1|XAUUSD@M15|3Y|1219|+0.06|-0.09..+0.22|1.1|OPEN|
|xauusd_vwap_ema_regime@v1|XAUUSD@M15|5Y|2118|-0.09|-0.20..+0.02|0.9|OPEN|
|xauusd_vwap_ema_regime@v1|XAUUSD@M15|10Y|4237|-0.09|-0.17..-0.02|0.9|AVOID|
