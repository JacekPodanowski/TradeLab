# FAMILY ichimoku_dax_kumo | GENERAL | versions 1/10
[GENERAL] Works on: GER40. Long when close crosses above the whole 26-bar-delayed Kumo cloud while the Tenkan is above the Kijun, the cloud colour is bullish (unshifted Senkou A above Senkou B), the Chikou span is positive (close above the close 26 bars ago) and the cloud is at least min_cloud_atr t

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
|ichimoku_dax_kumo@v1|GER40@H4|1Y|6|+0.17|-0.46..+0.79|1.8|n<100|
|ichimoku_dax_kumo@v1|GER40@H1|3Y|103|+0.06|-0.16..+0.27|1.1|OPEN|
|ichimoku_dax_kumo@v1|GER40@H4|10Y|86|+0.02|-0.13..+0.17|1.1|n<100|
|ichimoku_dax_kumo@v1|GER40@H1|5Y|195|+0.01|-0.14..+0.15|1.0|OPEN|
|ichimoku_dax_kumo@v1|GER40@H4|5Y|39|-0.02|-0.24..+0.21|0.9|n<100|
|ichimoku_dax_kumo@v1|GER40@H4|3Y|21|-0.04|-0.34..+0.25|0.9|n<100|
|ichimoku_dax_kumo@v1|GER40@H1|10Y|384|-0.05|-0.16..+0.06|0.9|OPEN|
|ichimoku_dax_kumo@v1|GER40@H1|1Y|35|-0.14|-0.38..+0.10|0.7|n<100|
