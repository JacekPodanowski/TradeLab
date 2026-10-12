# FAMILY xtiusd_below_ma20_reversion | GENERAL | versions 1/10
[GENERAL] Works on: XTIUSD. Buy WTI when price is more than 5% below its 20-day moving average; exit when price closes back above the average. Source: https://github.com/JavierLuqueGarcia/Crude-oil-Backtest (Jul 2026): 59 trades, Jan 2015-Jul 2026, 71.2% win, +74.5 pct-pts vs entry, +39 vs buy and h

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
|xtiusd_below_ma20_reversion@v1|XTIUSD@H4|3Y|24|+0.15|-0.10..+0.41|1.6|n<100|
|xtiusd_below_ma20_reversion@v1|XTIUSD@H4|1Y|7|+0.11|-0.47..+0.70|1.4|n<100|
|xtiusd_below_ma20_reversion@v1|XTIUSD@H4|5Y|45|+0.10|-0.08..+0.27|1.4|n<100|
|xtiusd_below_ma20_reversion@v1|XTIUSD@H4|10Y|79|-0.04|-0.18..+0.11|0.9|n<100|
