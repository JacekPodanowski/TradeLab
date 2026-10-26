# FAMILY gold_btc_dual_mom | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, BTCUSD. Weekly cross-asset rotation: every Wednesday go long the one of Gold (XAUUSD) or Bitcoin (BTCUSD) with the higher price momentum over $mom_bars H4 bars, only if that momentum is positive; if neither is positive hold cash. The position stays until the next Wednesda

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
|gold_btc_dual_mom@v1|XAUUSD@H4|1Y|39|+0.27|+0.07..+0.47|2.6|n<100|
|gold_btc_dual_mom@v1|XAUUSD@H4|3Y|79|+0.19|+0.06..+0.31|2.1|n<100|
|gold_btc_dual_mom@v1|XAUUSD@H4|5Y|115|+0.17|+0.07..+0.27|1.9|FAV|
|gold_btc_dual_mom@v1|XAUUSD@H4|10Y|171|+0.11|+0.03..+0.19|1.6|FAV|
|gold_btc_dual_mom@v1|BTCUSD@H4|3Y|83|+0.01|-0.11..+0.14|1.1|n<100|
|gold_btc_dual_mom@v1|BTCUSD@H4|10Y|238|-0.01|-0.09..+0.08|1.0|OPEN|
|gold_btc_dual_mom@v1|BTCUSD@H4|5Y|127|-0.03|-0.13..+0.08|0.9|OPEN|
|gold_btc_dual_mom@v1|BTCUSD@H4|1Y|19|-0.05|-0.27..+0.18|0.8|n<100|
