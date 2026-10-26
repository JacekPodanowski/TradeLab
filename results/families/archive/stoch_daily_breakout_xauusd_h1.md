# FAMILY stoch_daily_breakout_xauusd_h1 | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Gold H1. Buy: the stochastic signal line (%D) turns down from a peak while the open three bars ago is below the upper Bollinger band; place a buy stop at yesterday's high. Sell: %D turns up from a trough while the open three bars ago is above the lower Bollinger band; pla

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
|stoch_daily_breakout_xauusd_h1@v1|XAUUSD@H1|1Y|98|+0.18|+0.03..+0.33|1.5|n<100|
|stoch_daily_breakout_xauusd_h1@v1|XAUUSD@H1|3Y|229|+0.09|0.00..+0.18|1.3|FAV|
|stoch_daily_breakout_xauusd_h1@v1|XAUUSD@H1|5Y|344|+0.05|-0.01..+0.12|1.2|OPEN|
|stoch_daily_breakout_xauusd_h1@v1|XAUUSD@H1|10Y|659|+0.02|-0.03..+0.06|1.0|OPEN|
