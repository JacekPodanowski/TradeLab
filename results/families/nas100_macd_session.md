# FAMILY nas100_macd_session | GENERAL | versions 1/10
[GENERAL] Works on: NAS100 (US_TECH100). Classic MACD(12,26,9) histogram zero-line crossover on H1: buy when the histogram crosses from negative to positive, sell when it crosses positive to negative. Stop 2.5 x ATR(14), target 3.0 x ATR(14), close on market after 48 H1 bars if neither is hit. The s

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
|nas100_macd_session@v1|NAS100@H1|5Y|599|+0.08|+0.01..+0.15|1.2|FAV|
|nas100_macd_session@v1|NAS100@H1|3Y|361|+0.05|-0.04..+0.14|1.1|OPEN|
|nas100_macd_session@v1|NAS100@H1|10Y|1180|-0.03|-0.08..+0.02|0.9|OPEN|
|nas100_macd_session@v1|NAS100@H1|1Y|119|-0.05|-0.21..+0.11|0.9|OPEN|
