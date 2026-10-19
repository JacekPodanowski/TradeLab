# FAMILY xauusd_h4_breakout_ema | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD H4. Long only. v1 (an H4 close above the channel high above the EMA 200) and one change: no entry while golds 12-month (252 daily bars) return is negative. v3: v2 and one change: the 12-month gate asks a return above 10%, not above 0. v4: v3 and one change: the target is 1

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
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|1Y|43|+0.55|+0.18..+0.92|2.3|n<100|
|xauusd_h4_breakout_ema@v2|XAUUSD@H4|1Y|43|+0.55|+0.18..+0.92|2.3|n<100|
|xauusd_h4_breakout_ema@v3|XAUUSD@H4|1Y|43|+0.55|+0.18..+0.92|2.3|n<100|
|xauusd_h4_breakout_ema@v3|XAUUSD@H4|3Y|106|+0.46|+0.23..+0.69|2.0|FAV|
|xauusd_h4_breakout_ema@v4|XAUUSD@H4|1Y|55|+0.44|+0.17..+0.72|2.1|n<100|
|xauusd_h4_breakout_ema@v4|XAUUSD@H4|5Y|134|+0.43|+0.26..+0.60|2.1|FAV|
|xauusd_h4_breakout_ema@v4|XAUUSD@H4|3Y|129|+0.43|+0.25..+0.60|2.1|FAV|
|xauusd_h4_breakout_ema@v3|XAUUSD@H4|5Y|111|+0.42|+0.19..+0.64|1.8|FAV|
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|3Y|114|+0.38|+0.16..+0.60|1.8|FAV|
|xauusd_h4_breakout_ema@v2|XAUUSD@H4|3Y|114|+0.38|+0.16..+0.60|1.8|FAV|
|xauusd_h4_breakout_ema@v2|XAUUSD@H4|5Y|142|+0.33|+0.13..+0.52|1.6|FAV|
|xauusd_h4_breakout_ema@v4|XAUUSD@H4|10Y|212|+0.28|+0.15..+0.42|1.6|FAV|
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|5Y|168|+0.27|+0.09..+0.45|1.5|FAV|
|xauusd_h4_breakout_ema@v3|XAUUSD@H4|10Y|178|+0.27|+0.09..+0.44|1.5|FAV|
|xauusd_h4_breakout_ema@v2|XAUUSD@H4|10Y|241|+0.17|+0.02..+0.32|1.3|FAV|
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|10Y|325|+0.10|-0.03..+0.23|1.2|OPEN|
