# FAMILY xagusd_h1_ema_cross | GENERAL | versions 1/10
[GENERAL] Works on: XAGUSD H1. Both sides. EMA20/EMA100 cross with close on the winning side, ATR(14) expansion gate, stop 1.8 ATR, 2.2-ATR trail active only after ~0.5R profit, London-NY session. Source: https://pineify.app/mql5/silver-xagusd-expert-advisor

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
|xagusd_h1_ema_cross@v1|XAGUSD@H1|1Y|14|+0.24|-0.42..+0.89|1.5|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|3Y|14|+0.24|-0.42..+0.89|1.5|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|5Y|14|+0.24|-0.42..+0.89|1.5|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|10Y|16|+0.21|-0.38..+0.80|1.5|n<100|
