# FAMILY btc_asian_sweep_reclaim | GENERAL | versions 1/10
[GENERAL] BTCUSD only. Take the Asian-session range 00:00-08:00 UTC (high/low). Between 08:00 and 16:00 UTC, when price wicks below the range low and closes back above it while EMA50 > EMA200, go long (a stop-run reversal). Stop -2.5%, target 3:1 R, one trade a day. Source: colindayer/nas100-trader,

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
|btc_asian_sweep_reclaim@v1|BTCUSD@M15|1Y|72|+0.10|-0.04..+0.24|1.5|n<100|
|btc_asian_sweep_reclaim@v1|BTCUSD@M15|3Y|218|+0.08|-0.02..+0.17|1.3|OPEN|
|btc_asian_sweep_reclaim@v1|BTCUSD@H1|1Y|62|+0.07|-0.08..+0.22|1.3|n<100|
|btc_asian_sweep_reclaim@v1|BTCUSD@H1|3Y|204|+0.02|-0.09..+0.12|1.0|OPEN|
|btc_asian_sweep_reclaim@v1|BTCUSD@M15|5Y|313|0.00|-0.08..+0.09|1.0|OPEN|
|btc_asian_sweep_reclaim@v1|BTCUSD@H1|5Y|295|-0.05|-0.14..+0.04|0.9|OPEN|
|btc_asian_sweep_reclaim@v1|BTCUSD@M15|10Y|512|-0.09|-0.16..-0.02|0.8|AVOID|
|btc_asian_sweep_reclaim@v1|BTCUSD@H1|10Y|485|-0.12|-0.20..-0.05|0.7|AVOID|
