# FAMILY pgo_exact_f | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD. From formation pgo_exact, the Lab's recipe for a real edge whose 1-ATR trade failed (formations/to_strategy.py).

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
|pgo_exact_f@v1|BTCUSD@H4|5Y|127|+0.22|+0.01..+0.42|1.4|FAV|
|pgo_exact_f@v1|NAS100@H4|3Y|74|+0.21|-0.07..+0.49|1.4|n<100|
|pgo_exact_f@v1|BTCUSD@H4|10Y|225|+0.18|+0.02..+0.33|1.3|FAV|
|pgo_exact_f@v1|NAS100@H4|5Y|115|+0.16|-0.06..+0.38|1.3|OPEN|
|pgo_exact_f@v1|BTCUSD@H4|3Y|80|+0.12|-0.15..+0.38|1.2|n<100|
|pgo_exact_f@v1|XAUUSD@H4|1Y|30|+0.11|-0.33..+0.56|1.2|n<100|
|pgo_exact_f@v1|BTCUSD@H4|1Y|29|+0.07|-0.39..+0.52|1.1|n<100|
|pgo_exact_f@v1|XAUUSD@H4|5Y|114|+0.06|-0.16..+0.27|1.1|OPEN|
|pgo_exact_f@v1|XAUUSD@H4|10Y|219|+0.05|-0.10..+0.20|1.1|OPEN|
|pgo_exact_f@v1|USDJPY@H4|10Y|216|+0.04|-0.11..+0.20|1.1|OPEN|
|pgo_exact_f@v1|EURUSD@H4|10Y|193|+0.03|-0.14..+0.20|1.1|OPEN|
|pgo_exact_f@v1|NAS100@H4|10Y|224|+0.03|-0.12..+0.18|1.0|OPEN|
|pgo_exact_f@v1|XAUUSD@H4|3Y|73|0.00|-0.26..+0.27|1.0|n<100|
|pgo_exact_f@v1|USDJPY@H4|3Y|65|-0.03|-0.31..+0.25|1.0|n<100|
|pgo_exact_f@v1|USDJPY@H4|5Y|118|-0.03|-0.24..+0.18|1.0|OPEN|
|pgo_exact_f@v1|EURUSD@H4|5Y|104|-0.09|-0.32..+0.14|0.9|OPEN|
|pgo_exact_f@v1|EURUSD@H4|3Y|57|-0.09|-0.38..+0.20|0.9|n<100|
|pgo_exact_f@v1|NAS100@H4|1Y|20|-0.18|-0.70..+0.34|0.7|n<100|
|pgo_exact_f@v1|EURUSD@H4|1Y|17|-0.23|-0.71..+0.26|0.7|n<100|
|pgo_exact_f@v1|USDJPY@H4|1Y|21|-0.30|-0.79..+0.19|0.6|n<100|
