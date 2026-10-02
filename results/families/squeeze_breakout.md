# FAMILY squeeze_breakout | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, GBPUSD, NAS100, BTCUSD, XTIUSD. Bollinger Bands contract inside Keltner Channels (squeeze). When the squeeze ends, trade the breakout side if the H1 trend agrees. 2R target, trail after 1.5R.

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|squeeze_breakout@v1|★|4|0|-1.03|-1.11..-0.96|0.0|-4.1|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|squeeze_breakout@v1|NAS100@H1|1|-1.01|-|n<100|
|squeeze_breakout@v1|XAUUSD@M15|1|-1.03|-|n<100|
|squeeze_breakout@v1|NAS100@M30|1|-1.03|-|n<100|
|squeeze_breakout@v1|GBPUSD@M15|1|-1.06|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|squeeze_breakout@v1|SL|4|-1.03|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|squeeze_breakout@v1|4|-1.03|-1.02|-1.02|+0.02|+0.03|+0.03|

![equity](../charts/squeeze_breakout_equity.svg) ![hours](../charts/squeeze_breakout_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|squeeze_breakout@v1|NAS100@H1|3Y|45|+0.22|-0.08..+0.52|1.5|n<100|
|squeeze_breakout@v1|XTIUSD@H1|3Y|64|+0.20|-0.02..+0.43|1.6|n<100|
|squeeze_breakout@v1|NAS100@H1|1Y|20|+0.20|-0.26..+0.65|1.5|n<100|
|squeeze_breakout@v1|BTCUSD@H1|3Y|207|+0.15|+0.02..+0.28|1.4|FAV|
|squeeze_breakout@v1|BTCUSD@H1|5Y|313|+0.13|+0.02..+0.23|1.3|FAV|
|squeeze_breakout@v1|XTIUSD@H1|5Y|98|+0.12|-0.06..+0.30|1.3|n<100|
|squeeze_breakout@v1|NAS100@M15|1Y|69|+0.09|-0.18..+0.36|1.2|n<100|
|squeeze_breakout@v1|BTCUSD@M30|1Y|126|+0.08|-0.10..+0.26|1.2|OPEN|
|squeeze_breakout@v1|BTCUSD@H1|1Y|72|+0.08|-0.14..+0.30|1.2|n<100|
|squeeze_breakout@v1|XTIUSD@H1|10Y|180|+0.06|-0.08..+0.19|1.1|OPEN|
|squeeze_breakout@v1|BTCUSD@M15|1Y|174|+0.04|-0.12..+0.20|1.1|OPEN|
|squeeze_breakout@v1|NAS100@M30|3Y|230|+0.01|-0.13..+0.16|1.0|OPEN|
|squeeze_breakout@v1|NAS100@H1|5Y|79|+0.01|-0.20..+0.21|1.0|n<100|
|squeeze_breakout@v1|XAUUSD@M15|1Y|60|-0.01|-0.30..+0.28|1.0|n<100|
|squeeze_breakout@v1|NAS100@H1|10Y|146|-0.02|-0.17..+0.14|1.0|OPEN|
|squeeze_breakout@v1|XTIUSD@H1|1Y|28|-0.02|-0.35..+0.31|1.0|n<100|
|squeeze_breakout@v1|XAUUSD@M15|3Y|178|-0.02|-0.18..+0.14|1.0|OPEN|
|squeeze_breakout@v1|BTCUSD@H1|10Y|525|-0.02|-0.10..+0.06|0.9|OPEN|
|squeeze_breakout@v1|GBPUSD@M30|1Y|52|-0.04|-0.35..+0.27|0.9|n<100|
|squeeze_breakout@v1|BTCUSD@M30|3Y|382|-0.05|-0.15..+0.05|0.9|OPEN|
(+16 more → data/backtests.csv)
