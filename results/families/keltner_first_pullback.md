# FAMILY keltner_first_pullback | GENERAL | versions 1/10
[GENERAL] Works on: BTCUSD, XAUUSD, NAS100, GER40 H1 and H4. Long only. After a close above the 2.5-ATR upper Keltner band (keltner_breakout v6's entry), wait for the first bar that dips to the mid-line and closes back above it within 20 bars; buy that close, a 1.5-ATR stop, break-even at 1.5R, a 3R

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
|keltner_first_pullback@v1|GER40@H4|3Y|19|+0.38|-0.17..+0.93|2.1|n<100|
|keltner_first_pullback@v1|XAUUSD@H4|5Y|48|+0.34|-0.08..+0.76|1.7|n<100|
|keltner_first_pullback@v1|XAUUSD@H4|3Y|33|+0.30|-0.25..+0.86|1.5|n<100|
|keltner_first_pullback@v1|XAUUSD@H4|10Y|84|+0.20|-0.08..+0.48|1.4|n<100|
|keltner_first_pullback@v1|XAUUSD@H1|3Y|91|+0.15|-0.13..+0.43|1.2|n<100|
|keltner_first_pullback@v1|GER40@H4|5Y|35|+0.13|-0.23..+0.50|1.3|n<100|
|keltner_first_pullback@v1|GER40@H1|3Y|74|+0.12|-0.20..+0.44|1.2|n<100|
|keltner_first_pullback@v1|NAS100@H4|5Y|45|+0.08|-0.23..+0.40|1.2|n<100|
|keltner_first_pullback@v1|GER40@H1|5Y|118|+0.08|-0.17..+0.33|1.1|OPEN|
|keltner_first_pullback@v1|XAUUSD@H1|5Y|146|+0.06|-0.16..+0.28|1.1|OPEN|
|keltner_first_pullback@v1|BTCUSD@H4|5Y|25|+0.04|-0.38..+0.45|1.1|n<100|
|keltner_first_pullback@v1|NAS100@H4|3Y|24|+0.01|-0.42..+0.45|1.0|n<100|
|keltner_first_pullback@v1|NAS100@H1|5Y|130|0.00|-0.23..+0.23|1.0|OPEN|
|keltner_first_pullback@v1|XAUUSD@H1|10Y|264|-0.01|-0.17..+0.15|1.0|OPEN|
|keltner_first_pullback@v1|NAS100@H1|10Y|274|-0.03|-0.18..+0.12|1.0|OPEN|
|keltner_first_pullback@v1|GER40@H1|10Y|231|-0.04|-0.21..+0.13|0.9|OPEN|
|keltner_first_pullback@v1|BTCUSD@H4|3Y|16|-0.05|-0.63..+0.52|0.9|n<100|
|keltner_first_pullback@v1|NAS100@H4|10Y|81|-0.06|-0.28..+0.15|0.9|n<100|
|keltner_first_pullback@v1|BTCUSD@H4|10Y|60|-0.09|-0.36..+0.18|0.8|n<100|
|keltner_first_pullback@v1|GER40@H4|10Y|65|-0.13|-0.37..+0.12|0.8|n<100|
(+12 more → data/backtests.csv)
