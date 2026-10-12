# FAMILY ger40_four_ema_long | GENERAL | versions 2/10
[GENERAL] Works on: GER40. Long-only DAX variant of the "DAX 40 long trend" family. On 3-minute bars a fast EMA(2) crossing up through EMA(4) is bought only while the slower stack is bullish (EMA20 above EMA75 and close above EMA75) and ATR(14) is above a floor. Fixed point stop and percentage take-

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
|ger40_four_ema_long@v2|GER40@M5|1Y|204|+0.05|+0.02..+0.08|1.7|FAV|
|ger40_four_ema_long@v2|GER40@M1|1Y|223|+0.04|+0.01..+0.07|1.4|FAV|
|ger40_four_ema_long@v2|GER40@M5|3Y|607|+0.03|+0.01..+0.04|1.4|FAV|
|ger40_four_ema_long@v2|GER40@M1|3Y|435|+0.02|0.00..+0.04|1.2|OPEN|
|ger40_four_ema_long@v2|GER40@M5|5Y|1012|+0.02|+0.01..+0.03|1.2|FAV|
|ger40_four_ema_long@v2|GER40@M1|5Y|722|+0.01|0.00..+0.03|1.1|OPEN|
|ger40_four_ema_long@v2|GER40@M1|10Y|1046|+0.01|0.00..+0.02|1.1|OPEN|
|ger40_four_ema_long@v2|GER40@M5|10Y|1864|+0.01|0.00..+0.01|1.1|OPEN|
|ger40_four_ema_long@v1|GER40@M5|1Y|204|0.00|0.00..0.00|1.7|FAV|
|ger40_four_ema_long@v1|GER40@M1|1Y|223|0.00|0.00..0.00|1.4|FAV|
|ger40_four_ema_long@v1|GER40@M5|3Y|607|0.00|0.00..0.00|1.4|FAV|
|ger40_four_ema_long@v1|GER40@M1|3Y|435|0.00|0.00..0.00|1.2|FAV|
|ger40_four_ema_long@v1|GER40@M5|5Y|1012|0.00|0.00..0.00|1.2|FAV|
|ger40_four_ema_long@v1|GER40@M1|5Y|722|0.00|0.00..0.00|1.2|OPEN|
|ger40_four_ema_long@v1|GER40@M1|10Y|1046|0.00|0.00..0.00|1.1|OPEN|
|ger40_four_ema_long@v1|GER40@M5|10Y|1864|0.00|0.00..0.00|1.1|OPEN|
