# FAMILY xauusd_h4_breakout_ema | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Long only. Trend filter: H4 close above the 200-period EMA. Entry: an H4 bar closes above the previous 20-bar high (a Donchian break). Initial stop: 2 x ATR(14) below entry. Target: 2R (twice the stop distance). Risk 1% of equity per trade. Source: MQL5 CodeBase 77691, ht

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
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|3Y|114|+0.38|+0.16..+0.60|1.8|FAV|
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|5Y|168|+0.27|+0.09..+0.45|1.5|FAV|
|xauusd_h4_breakout_ema@v1|XAUUSD@H4|10Y|325|+0.10|-0.03..+0.23|1.2|OPEN|
