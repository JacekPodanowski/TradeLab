# FAMILY crypto_donchian_sma_trail_h4 | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD. Long on a close above the prior N-bar Donchian high plus BreakMargin x ATR(14), only when SMA(200) is rising (close of current bar above SMA(200) 14 bars ago); short symmetrically on the falling slope. Exit by an ATR(14) x trail trailing stop from bar one, no fixe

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
|crypto_donchian_sma_trail_h4@v1|ETHUSD@H4|1Y|16|+0.23|-0.35..+0.82|1.6|n<100|
|crypto_donchian_sma_trail_h4@v1|ETHUSD@H4|3Y|44|+0.23|-0.10..+0.56|1.7|n<100|
|crypto_donchian_sma_trail_h4@v1|ETHUSD@H4|5Y|71|+0.20|-0.04..+0.44|1.6|n<100|
|crypto_donchian_sma_trail_h4@v1|ETHUSD@H4|10Y|112|+0.14|-0.08..+0.36|1.3|OPEN|
|crypto_donchian_sma_trail_h4@v1|BTCUSD@H4|10Y|132|-0.04|-0.25..+0.17|0.9|OPEN|
|crypto_donchian_sma_trail_h4@v1|BTCUSD@H4|5Y|81|-0.07|-0.32..+0.17|0.9|n<100|
|crypto_donchian_sma_trail_h4@v1|BTCUSD@H4|1Y|19|-0.09|-0.58..+0.40|0.8|n<100|
|crypto_donchian_sma_trail_h4@v1|BTCUSD@H4|3Y|54|-0.19|-0.46..+0.08|0.6|n<100|
