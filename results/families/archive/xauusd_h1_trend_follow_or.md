# FAMILY xauusd_h1_trend_follow_or | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, H1. Long only. Trend filter: previous close above EMA(200). Momentum filter: ADX(14) >= 20. Entry: any one of three bar-close crossovers fires — MACD line crosses above its signal, Stochastic %K crosses above %D with %K below 60, or EMA(9) crosses above EMA(21). Stop 1.25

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
|xauusd_h1_trend_follow_or@v1|XAUUSD@H1|3Y|735|+0.03|-0.03..+0.09|1.1|OPEN|
|xauusd_h1_trend_follow_or@v1|XAUUSD@H1|1Y|244|+0.01|-0.09..+0.12|1.0|OPEN|
|xauusd_h1_trend_follow_or@v1|XAUUSD@H1|5Y|1164|0.00|-0.05..+0.05|1.0|OPEN|
|xauusd_h1_trend_follow_or@v1|XAUUSD@H1|10Y|2242|-0.05|-0.08..-0.01|0.9|AVOID|
