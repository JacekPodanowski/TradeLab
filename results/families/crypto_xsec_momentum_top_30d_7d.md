# FAMILY crypto_xsec_momentum_top_30d_7d | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, ETHUSD, XRPUSD, SOLUSD, XMRUSD. Long-only cross-sectional momentum from Starkiller Capital (Drogen, Hoffstein & Otte): every Thursday 00:00 UTC rank the coins by trailing 30-calendar-day return and hold the top-ranked coin for 7 days, then re-rank. Only while Bitcoin's 5-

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
|crypto_xsec_momentum_top_30d_7d@v1|XRPUSD@H4|1Y|3|+1.58|-2.21..+5.38|29.2|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XRPUSD@H4|10Y|6|+0.50|-1.08..+2.07|2.4|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XRPUSD@H4|3Y|6|+0.50|-1.08..+2.07|2.4|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XRPUSD@H4|5Y|6|+0.50|-1.08..+2.07|2.4|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|BTCUSD@H4|10Y|2|+0.14|-0.49..+0.77|-|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|BTCUSD@H4|1Y|2|+0.14|-0.49..+0.77|-|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|BTCUSD@H4|3Y|2|+0.14|-0.49..+0.77|-|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|BTCUSD@H4|5Y|2|+0.14|-0.49..+0.77|-|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XMRUSD@H4|10Y|9|-0.08|-0.63..+0.48|0.8|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XMRUSD@H4|3Y|9|-0.08|-0.63..+0.48|0.8|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XMRUSD@H4|5Y|9|-0.08|-0.63..+0.48|0.8|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|XMRUSD@H4|1Y|7|-0.08|-0.84..+0.68|0.8|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|ETHUSD@H4|10Y|10|-0.20|-1.08..+0.69|0.7|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|ETHUSD@H4|1Y|10|-0.20|-1.08..+0.69|0.7|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|ETHUSD@H4|3Y|10|-0.20|-1.08..+0.69|0.7|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|ETHUSD@H4|5Y|10|-0.20|-1.08..+0.69|0.7|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|SOLUSD@H4|10Y|1|-1.03|-|0.0|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|SOLUSD@H4|1Y|1|-1.03|-|0.0|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|SOLUSD@H4|3Y|1|-1.03|-|0.0|n<100|
|crypto_xsec_momentum_top_30d_7d@v1|SOLUSD@H4|5Y|1|-1.03|-|0.0|n<100|
