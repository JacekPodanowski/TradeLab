# FAMILY trend_filter_200dma_h4 | GENERAL | versions 1/10
[GENERAL] Works on: US500. Long-only trend filter: hold the index when price is above its ~200-day (1200 H4-bar) SMA, exit to cash when it drops below. Approximates the published 200-day SMA risk-on/risk-off rule on H4.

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
|trend_filter_200dma_h4@v1|US500@H4|3Y|10|+0.05|-0.09..+0.19|2.2|n<100|
|trend_filter_200dma_h4@v1|US500@H4|1Y|3|+0.01|-0.20..+0.22|1.2|n<100|
|trend_filter_200dma_h4@v1|US500@H4|10Y|48|0.00|-0.04..+0.04|1.0|n<100|
|trend_filter_200dma_h4@v1|US500@H4|5Y|28|-0.01|-0.06..+0.05|0.8|n<100|
