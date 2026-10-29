# FAMILY supertrend_ema200_trend | GENERAL | versions 3/10
[GENERAL] Works on: BTCUSD, XAUUSD. On H1 and H4, go long when the Supertrend (10, 3) flips up while the close is above the EMA 200 (short: the mirror); no target, the trade is held until the Supertrend flips back, with a wide 5-ATR safety stop. Source: "Bitcoin SuperFlip" (TradingView, open source,

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|supertrend_ema200_trend@v4|✕|1|0|-1.00|-|0.0|-1.0|-|n<100|
|supertrend_ema200_trend@v7|✕|4|0|-0.88|-1.16..-0.60|0.0|-3.5|-|n<100|
|supertrend_ema200_trend@v8|✕|6|0|-0.72|-0.96..-0.49|0.0|-4.3|-|n<100|
|supertrend_ema200_trend@v9|✕|3|33|+0.04|-2.59..+2.67|1.2|-0.5|-|n<100|
|supertrend_ema200_trend@v10|✕|5|0|-0.69|-1.04..-0.34|0.0|-3.4|-|n<100|
|supertrend_ema200_trend@v11|✕|2|0|-0.21|-0.44..+0.01|0.0|-0.4|-|n<100|
|supertrend_ema200_trend@v12|✕|3|33|-0.36|-3.06..+2.34|0.1|-1.2|-|n<100|
|supertrend_ema200_trend@v13|★|3|33|-0.39|-3.20..+2.42|0.1|-1.2|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|supertrend_ema200_trend@v12|BTCUSD@H1|1|+0.11|-|n<100|
|supertrend_ema200_trend@v9|BTCUSD@H1|3|+0.04|-2.59..+2.67|n<100|
|supertrend_ema200_trend@v12|BTCUSD@H4|1|-0.18|-|n<100|
|supertrend_ema200_trend@v13|BTCUSD@H4|1|-0.18|-|n<100|
|supertrend_ema200_trend@v11|BTCUSD@H1|2|-0.21|-0.44..+0.01|n<100|
|supertrend_ema200_trend@v10|BTCUSD@H4|1|-0.33|-|n<100|
|supertrend_ema200_trend@v13|BTCUSD@H1|2|-0.49|-4.06..+3.07|n<100|
|supertrend_ema200_trend@v8|BTCUSD@H1|4|-0.66|-1.33..+0.01|n<100|
|supertrend_ema200_trend@v8|BTCUSD@H4|1|-0.71|-|n<100|
|supertrend_ema200_trend@v7|BTCUSD@H1|2|-0.76|-2.45..+0.94|n<100|
|supertrend_ema200_trend@v10|BTCUSD@H1|4|-0.78|-1.29..-0.27|n<100|
|supertrend_ema200_trend@v7|XAUUSD@H4|1|-0.99|-|n<100|
|supertrend_ema200_trend@v8|XAUUSD@H4|1|-0.99|-|n<100|
|supertrend_ema200_trend@v12|XAUUSD@H1|1|-1.00|-|n<100|
|supertrend_ema200_trend@v4|BTCUSD@H1|1|-1.00|-|n<100|
|supertrend_ema200_trend@v7|XAUUSD@H1|1|-1.01|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|supertrend_ema200_trend@v10|SIGNAL|3|-0.47|
|supertrend_ema200_trend@v10|SL|2|-1.01|
|supertrend_ema200_trend@v11|SIGNAL|2|-0.21|
|supertrend_ema200_trend@v12|SIGNAL|2|-0.04|
|supertrend_ema200_trend@v12|SL|1|-1.00|
|supertrend_ema200_trend@v13|SIGNAL|2|-0.05|
|supertrend_ema200_trend@v13|SL|1|-1.06|
|supertrend_ema200_trend@v4|SL|1|-1.00|
|supertrend_ema200_trend@v7|SIGNAL|1|-0.49|
|supertrend_ema200_trend@v7|SL|3|-1.01|
|supertrend_ema200_trend@v8|SIGNAL|4|-0.58|
|supertrend_ema200_trend@v8|SL|2|-1.02|
(+1 more → data/trades.csv)

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

![equity](../charts/supertrend_ema200_trend_equity.svg) ![hours](../charts/supertrend_ema200_trend_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|supertrend_ema200_trend@v5|XAUUSD@H4|1Y|7|+1.34|-0.85..+3.52|4.5|n<100|
|supertrend_ema200_trend@v6|XAUUSD@H4|1Y|12|+1.33|+0.16..+2.50|9.5|n<100|
|supertrend_ema200_trend@v15|XAUUSD@H4|1Y|12|+1.09|+0.05..+2.13|9.7|n<100|
|supertrend_ema200_trend@v8|XAUUSD@H4|1Y|20|+1.07|0.00..+2.14|4.0|n<100|
|supertrend_ema200_trend@v4|XAUUSD@H4|1Y|20|+0.93|+0.04..+1.83|4.2|n<100|
|supertrend_ema200_trend@v7|XAUUSD@H4|1Y|20|+0.93|+0.04..+1.82|4.2|n<100|
|supertrend_ema200_trend@v12|XAUUSD@H4|1Y|27|+0.89|+0.23..+1.54|5.3|n<100|
|supertrend_ema200_trend@v13|XAUUSD@H4|1Y|27|+0.89|+0.23..+1.54|5.3|n<100|
|supertrend_ema200_trend@v14|XAUUSD@H4|1Y|27|+0.89|+0.23..+1.54|5.3|n<100|
|supertrend_ema200_trend@v10|XAUUSD@H4|1Y|19|+0.89|+0.09..+1.68|5.7|n<100|
|supertrend_ema200_trend@v15|BTCUSD@H4|3Y|32|+0.86|+0.21..+1.52|4.5|n<100|
|supertrend_ema200_trend@v15|BTCUSD@H4|10Y|87|+0.65|+0.22..+1.09|2.8|n<100|
|supertrend_ema200_trend@v11|XAUUSD@H1|3Y|72|+0.58|+0.22..+0.94|2.6|n<100|
|supertrend_ema200_trend@v6|XAUUSD@H4|3Y|38|+0.57|+0.07..+1.07|2.5|n<100|
|supertrend_ema200_trend@v15|XAUUSD@H1|3Y|72|+0.56|+0.28..+0.85|2.8|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v2|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H4|1Y|20|+0.55|+0.01..+1.10|4.0|n<100|
|supertrend_ema200_trend@v8|XAUUSD@H4|3Y|57|+0.55|+0.08..+1.02|2.3|n<100|
|supertrend_ema200_trend@v15|XAUUSD@H1|1Y|31|+0.55|+0.12..+0.98|2.7|n<100|
(+220 more → data/backtests.csv)
