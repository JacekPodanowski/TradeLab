# FAMILY usdjpy_spx_selloff_rebound | GENERAL | versions 1/10
[GENERAL] Works on: USDJPY (signal read from US500). Cross-asset mean reversion. At 23:00 UTC, if the latest US500 daily return is below $spx_sd standard deviations of its last 60 daily returns (a big down day), buy USDJPY; hold one night and exit about 22h later (~20:55 UTC next day), long only. Fr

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
|usdjpy_spx_selloff_rebound@v1|USDJPY@H1|1Y|59|+0.20|-0.10..+0.50|1.4|n<100|
|usdjpy_spx_selloff_rebound@v1|USDJPY@H1|3Y|179|+0.12|-0.04..+0.29|1.3|OPEN|
|usdjpy_spx_selloff_rebound@v1|USDJPY@H1|10Y|593|+0.07|-0.01..+0.16|1.1|OPEN|
|usdjpy_spx_selloff_rebound@v1|USDJPY@H1|5Y|311|+0.06|-0.06..+0.18|1.1|OPEN|
