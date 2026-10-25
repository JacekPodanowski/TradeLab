# FAMILY m15_exhaustion_reversal_wide | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD, EURJPY, GBPJPY, XAUUSD, XAGUSD. After 4 same-direction M15 bars, a low-range "churn" bar (body below 0.3 ATR) that sets no new extreme signals exhaustion; take the opposite side on the next bar open. Source stop is the signa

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
|m15_exhaustion_reversal_wide@v1|NZDUSD@M30|3Y|1|+0.94|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPUSD@M30|1Y|1|+0.94|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPUSD@M30|3Y|1|+0.94|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPUSD@M30|10Y|3|+0.93|+0.89..+0.98|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPUSD@M30|5Y|2|+0.92|+0.83..+1.02|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPUSD@M15|3Y|1|+0.91|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|AUDUSD@M30|10Y|1|+0.89|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|EURJPY@M30|3Y|2|+0.89|+0.75..+1.03|-|n<100|
|m15_exhaustion_reversal_wide@v1|EURJPY@M30|5Y|2|+0.89|+0.75..+1.03|-|n<100|
|m15_exhaustion_reversal_wide@v1|EURJPY@M30|1Y|1|+0.87|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|NZDUSD@M15|5Y|1|+0.86|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|USDCAD@M30|10Y|3|+0.81|+0.67..+0.95|-|n<100|
|m15_exhaustion_reversal_wide@v1|XAUUSD@M15|1Y|1|+0.80|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|USDCAD@M30|1Y|2|+0.77|+0.46..+1.08|-|n<100|
|m15_exhaustion_reversal_wide@v1|USDCAD@M30|3Y|2|+0.77|+0.46..+1.08|-|n<100|
|m15_exhaustion_reversal_wide@v1|USDCAD@M30|5Y|2|+0.77|+0.46..+1.08|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPJPY@M30|10Y|1|+0.75|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPJPY@M30|5Y|1|+0.75|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPJPY@M15|1Y|1|+0.75|-|-|n<100|
|m15_exhaustion_reversal_wide@v1|GBPJPY@M15|3Y|1|+0.75|-|-|n<100|
(+90 more → data/backtests.csv)
