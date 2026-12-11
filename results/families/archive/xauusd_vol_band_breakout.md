# FAMILY xauusd_vol_band_breakout | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Close breaks beyond a 20-bar mean +/- 2 standard deviations on H1 gold; enter in the breakout direction; exit when price returns to the mean (mid band). Vendor-sourced (octohex.com, "Gold Volatility Breakout 20.2sigma 1H"), unverified: backtest Dec 2025-Oct 2026, +14.3% a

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
|xauusd_vol_band_breakout@v1|XAUUSD@H1|1Y|254|+0.06|-0.09..+0.20|1.1|OPEN|
|xauusd_vol_band_breakout@v1|XAUUSD@H1|3Y|772|+0.03|-0.05..+0.11|1.1|OPEN|
|xauusd_vol_band_breakout@v1|XAUUSD@H1|5Y|1299|0.00|-0.06..+0.06|1.0|OPEN|
|xauusd_vol_band_breakout@v1|XAUUSD@H1|10Y|2543|-0.01|-0.05..+0.03|1.0|OPEN|
