# FAMILY fx_ema_cross_daily_trend | GENERAL | versions 2/10
[GENERAL] Works on: EURUSD, GBPUSD. v2: v1 with its 3-ATR target replaced by the opposite EMA cross. On H1, go long when EMA 21 crosses above EMA 50 while price is above the daily EMA 200 (short: the mirror); stop 1.5 ATR, target 3 ATR, closed before the weekend. Hypothesis: a short trend turning in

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
|fx_ema_cross_daily_trend@v2|EURUSD@H1|1Y|51|+0.18|-0.33..+0.69|1.3|n<100|
|fx_ema_cross_daily_trend@v1|EURUSD@H1|3Y|152|+0.11|-0.09..+0.31|1.2|OPEN|
|fx_ema_cross_daily_trend@v2|GBPUSD@H1|5Y|238|+0.08|-0.17..+0.32|1.1|OPEN|
|fx_ema_cross_daily_trend@v1|EURUSD@H1|5Y|215|+0.06|-0.11..+0.22|1.1|OPEN|
|fx_ema_cross_daily_trend@v2|EURUSD@H1|3Y|152|+0.04|-0.28..+0.36|1.1|OPEN|
|fx_ema_cross_daily_trend@v1|GBPUSD@H1|5Y|231|+0.04|-0.13..+0.20|1.1|OPEN|
|fx_ema_cross_daily_trend@v2|GBPUSD@H1|3Y|173|+0.03|-0.27..+0.33|1.0|OPEN|
|fx_ema_cross_daily_trend@v1|EURUSD@H1|10Y|478|+0.02|-0.09..+0.12|1.0|OPEN|
|fx_ema_cross_daily_trend@v1|GBPUSD@H1|1Y|55|+0.01|-0.41..+0.44|1.0|n<100|
|fx_ema_cross_daily_trend@v1|EURUSD@H1|1Y|51|0.00|-0.32..+0.32|1.0|n<100|
|fx_ema_cross_daily_trend@v2|EURUSD@H1|10Y|482|-0.01|-0.17..+0.15|1.0|OPEN|
|fx_ema_cross_daily_trend@v1|GBPUSD@H1|3Y|167|-0.02|-0.22..+0.17|1.0|OPEN|
|fx_ema_cross_daily_trend@v1|GBPUSD@H1|10Y|503|-0.05|-0.15..+0.05|0.9|OPEN|
|fx_ema_cross_daily_trend@v2|GBPUSD@H1|10Y|512|-0.06|-0.21..+0.09|0.9|OPEN|
|fx_ema_cross_daily_trend@v2|EURUSD@H1|5Y|263|-0.07|-0.29..+0.14|0.9|OPEN|
|fx_ema_cross_daily_trend@v2|GBPUSD@H1|1Y|58|-0.22|-0.58..+0.14|0.7|n<100|
