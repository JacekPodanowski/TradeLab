# FAMILY gold_london_range_breakout_xauusd | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. London-open breakout of the Asian session range on gold, with OCO stops, a range-size filter and a 2.5R target. Revisits the failed london_open_orb / asian_range_sweep lines with a different exit (2.5R fixed, BE at 1.5R) and a range filter. Source: MQL5 blog "London Break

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
|gold_london_range_breakout_xauusd@v1|XAUUSD@M15|5Y|91|+0.15|-0.05..+0.34|1.4|n<100|
|gold_london_range_breakout_xauusd@v1|XAUUSD@M15|3Y|61|+0.07|-0.15..+0.30|1.2|n<100|
|gold_london_range_breakout_xauusd@v1|XAUUSD@M15|10Y|158|-0.03|-0.18..+0.11|0.9|OPEN|
|gold_london_range_breakout_xauusd@v1|XAUUSD@M15|1Y|24|-0.16|-0.46..+0.14|0.6|n<100|
