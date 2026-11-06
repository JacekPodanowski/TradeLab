# FAMILY pdh_failed_breakout_short | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500. Short reversal when a breakout above the previous day's high fails on the next bar. Revisits the PDH breakout family with an exhaustion entry instead of a retest. Source: anglerchampion/previous-day-reversal-strategy (NIFTY 100, 2015-2026, 1415 signals, 74.3% win a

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
|pdh_failed_breakout_short@v1|NAS100@M15|1Y|98|+0.36|-0.03..+0.75|1.6|n<100|
|pdh_failed_breakout_short@v1|NAS100@M15|3Y|303|+0.18|-0.04..+0.40|1.3|OPEN|
|pdh_failed_breakout_short@v1|NAS100@M15|5Y|477|+0.09|-0.07..+0.26|1.1|OPEN|
|pdh_failed_breakout_short@v1|US500@M15|1Y|92|-0.05|-0.30..+0.20|0.9|n<100|
|pdh_failed_breakout_short@v1|NAS100@M15|10Y|990|-0.07|-0.17..+0.04|0.9|OPEN|
|pdh_failed_breakout_short@v1|US500@M15|5Y|438|-0.08|-0.21..+0.04|0.9|OPEN|
|pdh_failed_breakout_short@v1|US500@M15|3Y|272|-0.09|-0.24..+0.05|0.8|OPEN|
|pdh_failed_breakout_short@v1|US500@M15|10Y|901|-0.14|-0.23..-0.05|0.8|AVOID|
