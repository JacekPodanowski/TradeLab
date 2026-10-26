# FAMILY gold_friday_reversal | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. On Friday, trade against Thursday's daily candle: if Thursday closed below its open, go long; if it closed above its open, go short. Exit at the Friday close (no fixed target in the source). Source: MQL5 blog "Day of the week as an entry factor" (post 771715).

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
|gold_friday_reversal@v1|XAUUSD@H1|10Y|510|+0.05|-0.03..+0.14|1.1|OPEN|
|gold_friday_reversal@v1|XAUUSD@H1|3Y|153|+0.05|-0.12..+0.21|1.1|OPEN|
|gold_friday_reversal@v1|XAUUSD@H1|5Y|255|+0.03|-0.10..+0.15|1.1|OPEN|
|gold_friday_reversal@v1|XAUUSD@H1|1Y|51|-0.08|-0.31..+0.15|0.8|n<100|
