# FAMILY volatility_regime_momentum | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, EURUSD, USDJPY, NAS100, US500, XTIUSD. Long-only momentum on the daily regime: enter when the D1 20-bar price change divided by D1 ATR(14) exceeds 0.5, price is above the D1 SMA(200), and D1 ATR(14) is at least 95% of its value 5 bars earlier (soft volatility expansion). 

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
|volatility_regime_momentum@v1|XAUUSD@H4|1Y|23|+0.21|0.00..+0.42|2.3|n<100|
|volatility_regime_momentum@v1|XTIUSD@H4|1Y|11|+0.14|-0.22..+0.50|1.6|n<100|
|volatility_regime_momentum@v1|XAUUSD@H4|3Y|60|+0.11|-0.01..+0.23|1.6|n<100|
|volatility_regime_momentum@v1|US500@H4|1Y|14|+0.09|-0.07..+0.24|1.9|n<100|
|volatility_regime_momentum@v1|EURUSD@H4|1Y|18|+0.09|-0.07..+0.24|1.7|n<100|
|volatility_regime_momentum@v1|US500@H4|3Y|47|+0.07|-0.03..+0.18|1.5|n<100|
|volatility_regime_momentum@v1|XTIUSD@H4|5Y|40|+0.07|-0.06..+0.20|1.4|n<100|
|volatility_regime_momentum@v1|XAUUSD@H4|5Y|82|+0.06|-0.04..+0.16|1.3|n<100|
|volatility_regime_momentum@v1|XTIUSD@H4|10Y|80|+0.06|-0.03..+0.15|1.4|n<100|
|volatility_regime_momentum@v1|NAS100@H4|3Y|50|+0.05|-0.05..+0.16|1.4|n<100|
|volatility_regime_momentum@v1|NAS100@H4|1Y|14|+0.05|-0.15..+0.26|1.4|n<100|
|volatility_regime_momentum@v1|NAS100@H4|5Y|67|+0.04|-0.04..+0.13|1.3|n<100|
|volatility_regime_momentum@v1|EURUSD@H4|3Y|42|+0.04|-0.05..+0.13|1.3|n<100|
|volatility_regime_momentum@v1|XTIUSD@H4|3Y|28|+0.04|-0.12..+0.20|1.2|n<100|
|volatility_regime_momentum@v1|EURUSD@H4|10Y|96|+0.04|-0.04..+0.11|1.2|n<100|
|volatility_regime_momentum@v1|EURUSD@H4|5Y|53|+0.03|-0.05..+0.12|1.2|n<100|
|volatility_regime_momentum@v1|USDJPY@H4|5Y|69|+0.03|-0.06..+0.13|1.2|n<100|
|volatility_regime_momentum@v1|US500@H4|5Y|64|+0.03|-0.07..+0.12|1.2|n<100|
|volatility_regime_momentum@v1|USDJPY@H4|1Y|12|+0.01|-0.20..+0.22|1.1|n<100|
|volatility_regime_momentum@v1|NAS100@H4|10Y|139|+0.01|-0.05..+0.07|1.1|OPEN|
(+4 more → data/backtests.csv)
