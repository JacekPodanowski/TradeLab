# FAMILY gold_propfirm_pm_mr | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long only, NY PM 11:30-15:00 ET and Asia 18:00-02:00 ET. Mean reversion: ADX(14)<=30, close below lower Bollinger Band(20,2.0), RSI(14)<25. Stop 1.7 ATR, trailing 1.0 ATR after +1.0 ATR profit, runner target 3R. Source: TradingView script 7fdK8QOM (mattkelly914).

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
|gold_propfirm_pm_mr@v1|XAUUSD@M15|5Y|55|+0.29|+0.04..+0.54|1.8|n<100|
|gold_propfirm_pm_mr@v1|XAUUSD@M15|3Y|38|+0.27|-0.04..+0.58|1.7|n<100|
|gold_propfirm_pm_mr@v1|XAUUSD@M15|10Y|127|+0.05|-0.10..+0.21|1.1|OPEN|
|gold_propfirm_pm_mr@v1|XAUUSD@M15|1Y|15|+0.02|-0.52..+0.56|1.0|n<100|
|gold_propfirm_pm_mr@v1|XAUUSD@M5|3Y|165|-0.02|-0.17..+0.13|1.0|OPEN|
|gold_propfirm_pm_mr@v1|XAUUSD@M5|1Y|48|-0.08|-0.35..+0.18|0.9|n<100|
|gold_propfirm_pm_mr@v1|XAUUSD@M5|5Y|269|-0.08|-0.20..+0.03|0.9|OPEN|
|gold_propfirm_pm_mr@v1|XAUUSD@M5|10Y|540|-0.17|-0.26..-0.09|0.7|AVOID|
