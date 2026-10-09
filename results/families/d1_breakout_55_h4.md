# FAMILY d1_breakout_55_h4 | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, XAGUSD, AUDUSD, USDCAD, ETHUSD. Levels and trend on slow bars (owner's direction, PLAN.md Inventions 6): go long when an H4 close breaks above the highest high of the last 55 closed days (short: below the 55-da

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
|d1_breakout_55_h4@v1|XTIUSD@H4|1Y|4|+2.57|-4.22..+9.37|9.8|n<100|
|d1_breakout_55_h4@v1|XAGUSD@H4|1Y|4|+2.16|-2.41..+6.73|5.1|n<100|
|d1_breakout_55_h4@v1|XAUUSD@H4|1Y|5|+1.37|-3.38..+6.12|3.0|n<100|
|d1_breakout_55_h4@v1|BTCUSD@H4|10Y|44|+1.35|-0.64..+3.33|2.7|n<100|
|d1_breakout_55_h4@v1|XAUUSD@H4|3Y|13|+0.97|-0.81..+2.74|2.4|n<100|
|d1_breakout_55_h4@v1|ETHUSD@H4|3Y|15|+0.84|-0.44..+2.12|2.8|n<100|
|d1_breakout_55_h4@v1|ETHUSD@H4|1Y|6|+0.75|-0.86..+2.35|3.1|n<100|
|d1_breakout_55_h4@v1|XTIUSD@H4|3Y|12|+0.66|-1.11..+2.43|2.5|n<100|
|d1_breakout_55_h4@v1|XAUUSD@H4|5Y|20|+0.52|-0.63..+1.66|1.8|n<100|
|d1_breakout_55_h4@v1|XTIUSD@H4|10Y|36|+0.51|-0.27..+1.28|2.0|n<100|
|d1_breakout_55_h4@v1|ETHUSD@H4|10Y|39|+0.48|-0.83..+1.78|1.6|n<100|
|d1_breakout_55_h4@v1|USDJPY@H4|5Y|24|+0.43|-0.25..+1.11|2.0|n<100|
|d1_breakout_55_h4@v1|ETHUSD@H4|5Y|27|+0.37|-0.38..+1.13|1.7|n<100|
|d1_breakout_55_h4@v1|XTIUSD@H4|5Y|22|+0.22|-0.74..+1.17|1.4|n<100|
|d1_breakout_55_h4@v1|USDJPY@H4|3Y|14|+0.18|-0.39..+0.75|1.5|n<100|
|d1_breakout_55_h4@v1|BTCUSD@H4|3Y|19|+0.16|-0.63..+0.94|1.2|n<100|
|d1_breakout_55_h4@v1|BTCUSD@H4|5Y|30|+0.12|-0.44..+0.68|1.2|n<100|
|d1_breakout_55_h4@v1|XAUUSD@H4|10Y|44|+0.08|-0.50..+0.67|1.1|n<100|
|d1_breakout_55_h4@v1|NAS100@H4|3Y|16|+0.07|-0.64..+0.79|1.1|n<100|
|d1_breakout_55_h4@v1|BTCUSD@H4|1Y|8|+0.06|-0.85..+0.96|1.1|n<100|
(+32 more → data/backtests.csv)
