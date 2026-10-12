# FAMILY keltner_breakout | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, XTIUSD, GER40. Long-only volatility breakout: go long when the close crosses above the upper Keltner band (an EMA mid plus an ATR-scaled corridor); exit when the close crosses back below the EMA mid-line. Sources: tradingstrategies.work "Keltner Channel Br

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
|keltner_breakout@v1|XAUUSD@H4|1Y|31|+0.39|+0.10..+0.67|3.1|n<100|
|keltner_breakout@v1|XTIUSD@H4|1Y|22|+0.35|-0.25..+0.94|2.2|n<100|
|keltner_breakout@v1|XAUUSD@H1|1Y|84|+0.29|+0.08..+0.50|2.0|n<100|
|keltner_breakout@v1|XAUUSD@H4|3Y|91|+0.25|+0.08..+0.42|2.0|n<100|
|keltner_breakout@v1|BTCUSD@H4|10Y|215|+0.20|+0.04..+0.36|1.5|FAV|
|keltner_breakout@v1|BTCUSD@H4|5Y|113|+0.20|-0.03..+0.43|1.5|OPEN|
|keltner_breakout@v1|BTCUSD@H4|3Y|79|+0.17|-0.11..+0.45|1.4|n<100|
|keltner_breakout@v1|GER40@H1|3Y|220|+0.14|0.00..+0.28|1.4|OPEN|
|keltner_breakout@v1|XAUUSD@H1|3Y|251|+0.14|+0.01..+0.27|1.4|FAV|
|keltner_breakout@v1|GER40@H4|3Y|78|+0.13|-0.05..+0.32|1.4|n<100|
|keltner_breakout@v1|XAUUSD@H4|5Y|148|+0.12|-0.01..+0.25|1.4|OPEN|
|keltner_breakout@v1|GER40@H4|10Y|242|+0.10|0.00..+0.20|1.3|FAV|
|keltner_breakout@v1|GER40@H1|5Y|359|+0.10|-0.01..+0.20|1.3|OPEN|
|keltner_breakout@v1|XAUUSD@H4|10Y|275|+0.08|-0.02..+0.17|1.2|OPEN|
|keltner_breakout@v1|BTCUSD@H1|10Y|603|+0.07|-0.02..+0.17|1.2|OPEN|
|keltner_breakout@v1|NAS100@H1|5Y|410|+0.07|-0.02..+0.16|1.2|OPEN|
|keltner_breakout@v1|GER40@H4|5Y|126|+0.06|-0.07..+0.20|1.2|OPEN|
|keltner_breakout@v1|NAS100@H4|3Y|98|+0.06|-0.09..+0.20|1.2|n<100|
|keltner_breakout@v1|NAS100@H4|5Y|161|+0.06|-0.05..+0.16|1.2|OPEN|
|keltner_breakout@v1|XAUUSD@H1|10Y|765|+0.05|-0.02..+0.11|1.1|OPEN|
(+20 more → data/backtests.csv)
