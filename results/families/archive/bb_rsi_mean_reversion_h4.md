# FAMILY bb_rsi_mean_reversion_h4 | GENERAL | versions 2/10
[GENERAL] Works on: EURUSD, GBPUSD H4. v1 (fade a close back inside the Bollinger band after an RSI(8) extreme, 75-pip stop) and one change: the source's 150-pip target, which v1 wrote as target: and so never ran.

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
|bb_rsi_mean_reversion_h4@v1|GBPUSD@H4|1Y|66|+0.07|-0.12..+0.26|1.2|n<100|
|bb_rsi_mean_reversion_h4@v2|GBPUSD@H4|1Y|66|+0.07|-0.12..+0.25|1.2|n<100|
|bb_rsi_mean_reversion_h4@v2|EURUSD@H4|3Y|187|+0.06|-0.03..+0.15|1.2|OPEN|
|bb_rsi_mean_reversion_h4@v1|EURUSD@H4|3Y|186|+0.06|-0.03..+0.15|1.2|OPEN|
|bb_rsi_mean_reversion_h4@v2|EURUSD@H4|5Y|311|+0.06|-0.02..+0.13|1.2|OPEN|
|bb_rsi_mean_reversion_h4@v1|EURUSD@H4|5Y|310|+0.06|-0.02..+0.13|1.2|OPEN|
|bb_rsi_mean_reversion_h4@v2|GBPUSD@H4|3Y|186|+0.05|-0.06..+0.16|1.1|OPEN|
|bb_rsi_mean_reversion_h4@v1|GBPUSD@H4|3Y|185|+0.04|-0.07..+0.15|1.1|OPEN|
|bb_rsi_mean_reversion_h4@v2|GBPUSD@H4|10Y|669|+0.04|-0.02..+0.10|1.1|OPEN|
|bb_rsi_mean_reversion_h4@v1|GBPUSD@H4|10Y|655|+0.02|-0.04..+0.09|1.1|OPEN|
|bb_rsi_mean_reversion_h4@v2|GBPUSD@H4|5Y|322|+0.02|-0.06..+0.11|1.1|OPEN|
|bb_rsi_mean_reversion_h4@v1|GBPUSD@H4|5Y|320|+0.01|-0.07..+0.09|1.0|OPEN|
|bb_rsi_mean_reversion_h4@v2|EURUSD@H4|1Y|62|+0.01|-0.15..+0.17|1.0|n<100|
|bb_rsi_mean_reversion_h4@v1|EURUSD@H4|1Y|62|0.00|-0.16..+0.15|1.0|n<100|
|bb_rsi_mean_reversion_h4@v1|EURUSD@H4|10Y|647|-0.02|-0.07..+0.03|0.9|OPEN|
|bb_rsi_mean_reversion_h4@v2|EURUSD@H4|10Y|650|-0.02|-0.07..+0.03|0.9|OPEN|
