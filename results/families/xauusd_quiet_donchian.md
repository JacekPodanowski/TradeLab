# FAMILY xauusd_quiet_donchian | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Daily gold. Long when the D1 close is above the highest close of the prior N days (N = 55 System 2, or 20 System 1) AND above the 200-day EMA AND ADX(14) is under $adx_max (the "quiet market" filter: the source found calm gold produces the best breakouts). Stop 2 x ATR(14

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
|xauusd_quiet_donchian@v1|XAUUSD@H4|1Y|1|+1.00|-|-|n<100|
|xauusd_quiet_donchian@v1|XAUUSD@H4|3Y|11|+0.16|-0.09..+0.41|2.6|n<100|
|xauusd_quiet_donchian@v1|XAUUSD@H4|5Y|16|+0.10|-0.07..+0.28|2.1|n<100|
|xauusd_quiet_donchian@v1|XAUUSD@H4|10Y|24|+0.05|-0.06..+0.17|1.6|n<100|
