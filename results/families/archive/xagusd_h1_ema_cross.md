# FAMILY xagusd_h1_ema_cross | GENERAL | versions 2/10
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
|xagusd_h1_ema_cross@v2|XAGUSD@H1|1Y|6|+0.54|-0.41..+1.48|3.6|n<100|
|xagusd_h1_ema_cross@v2|XAGUSD@H1|3Y|8|+0.47|-0.20..+1.13|3.8|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|1Y|14|+0.24|-0.41..+0.90|1.5|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|3Y|14|+0.24|-0.41..+0.90|1.5|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|5Y|14|+0.24|-0.41..+0.90|1.5|n<100|
|xagusd_h1_ema_cross@v1|XAGUSD@H1|10Y|16|+0.22|-0.38..+0.81|1.5|n<100|
|xagusd_h1_ema_cross@v2|XAGUSD@H1|10Y|28|+0.18|-0.21..+0.57|1.5|n<100|
|xagusd_h1_ema_cross@v2|XAGUSD@H1|5Y|15|+0.14|-0.30..+0.58|1.4|n<100|
