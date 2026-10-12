# FAMILY ger40_ma_stack_rsi_engulf_long | GENERAL | versions 1/10
[GENERAL] Works on: GER40. Long-only DAX trend continuation. On H1, buy when the 21/50/200 SMA stack is fully bullish (low above SMA21, SMA21 above SMA50, SMA50 above SMA200), RSI(14) is rising between 50 and 69, and the bar is a bullish engulfing bar with a body over 7 points. Stop 3.0 ATR below an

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
|ger40_ma_stack_rsi_engulf_long@v1|GER40@H1|3Y|182|+0.10|-0.02..+0.22|1.2|OPEN|
|ger40_ma_stack_rsi_engulf_long@v1|GER40@H1|5Y|285|+0.09|-0.01..+0.18|1.2|OPEN|
|ger40_ma_stack_rsi_engulf_long@v1|GER40@H1|10Y|537|0.00|-0.07..+0.06|1.0|OPEN|
|ger40_ma_stack_rsi_engulf_long@v1|GER40@H1|1Y|62|-0.04|-0.26..+0.17|0.9|n<100|
