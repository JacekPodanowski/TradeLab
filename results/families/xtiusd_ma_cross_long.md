# FAMILY xtiusd_ma_cross_long | GENERAL | versions 1/10
[GENERAL] Works on: XTIUSD. Daily simple-moving-average trend. Enter long when the fast SMA crosses above the slow SMA; go flat when it crosses back below. Source: ryan-deeny, "momentum-backtest" (WTI CL=F, MA(20/50) long-only, 5 years 2021-2026): +12.3% total vs buy&hold +37.8%, Sharpe 0.24, max dr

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
|xtiusd_ma_cross_long@v1|XTIUSD@H4|1Y|2|+3.17|-24.79..+31.12|6.0|n<100|
|xtiusd_ma_cross_long@v1|XTIUSD@H4|5Y|10|+0.50|-1.52..+2.52|1.5|n<100|
|xtiusd_ma_cross_long@v1|XTIUSD@H4|3Y|6|+0.25|-2.71..+3.21|1.2|n<100|
|xtiusd_ma_cross_long@v1|XTIUSD@H4|10Y|12|-0.03|-1.46..+1.40|1.0|n<100|
