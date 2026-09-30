# FAMILY squeeze_breakout | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, GBPUSD, NAS100, BTCUSD, XTIUSD. Bollinger Bands contract inside Keltner Channels (squeeze). When the squeeze ends, trade the breakout side if the H1 trend agrees. 2R target, trail after 1.5R.

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|squeeze_breakout@v1|NAS100@H1|3Y|44|+0.18|-0.17..+0.54|1.4|n<100|
|squeeze_breakout@v1|NAS100@M15|1Y|73|+0.17|-0.15..+0.49|1.3|n<100|
|squeeze_breakout@v1|BTCUSD@H1|1Y|72|+0.17|-0.11..+0.44|1.4|n<100|
|squeeze_breakout@v1|BTCUSD@H1|3Y|207|+0.14|-0.01..+0.30|1.4|OPEN|
|squeeze_breakout@v1|BTCUSD@H1|5Y|309|+0.13|+0.01..+0.26|1.3|FAV|
|squeeze_breakout@v1|XTIUSD@H1|3Y|66|+0.12|-0.14..+0.38|1.3|n<100|
|squeeze_breakout@v1|XTIUSD@H1|5Y|98|+0.12|-0.09..+0.34|1.3|n<100|
|squeeze_breakout@v1|BTCUSD@M15|1Y|173|+0.11|-0.09..+0.30|1.2|OPEN|
|squeeze_breakout@v1|NAS100@H1|1Y|19|+0.10|-0.45..+0.64|1.2|n<100|
|squeeze_breakout@v1|BTCUSD@M30|1Y|123|+0.06|-0.16..+0.28|1.1|OPEN|
|squeeze_breakout@v1|XTIUSD@H1|10Y|179|+0.05|-0.12..+0.21|1.1|OPEN|
|squeeze_breakout@v1|XAUUSD@M15|1Y|59|+0.04|-0.31..+0.39|1.1|n<100|
|squeeze_breakout@v1|NAS100@M30|5Y|382|+0.03|-0.11..+0.16|1.0|OPEN|
|squeeze_breakout@v1|NAS100@H1|5Y|80|+0.02|-0.22..+0.27|1.1|n<100|
|squeeze_breakout@v1|NAS100@M30|3Y|227|+0.02|-0.15..+0.20|1.0|OPEN|
|squeeze_breakout@v1|GBPUSD@M30|1Y|58|+0.02|-0.33..+0.37|1.0|n<100|
|squeeze_breakout@v1|XAUUSD@M15|3Y|179|+0.01|-0.18..+0.21|1.0|OPEN|
|squeeze_breakout@v1|NAS100@M30|10Y|689|+0.01|-0.09..+0.11|1.0|OPEN|
|squeeze_breakout@v1|BTCUSD@H1|10Y|519|0.00|-0.10..+0.09|1.0|OPEN|
|squeeze_breakout@v1|XAUUSD@M15|5Y|306|-0.01|-0.16..+0.13|1.0|OPEN|
(+20 more → data/backtests.csv)
