# FAMILY stoch_oversold_gold_h4 | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Backtrex replication of the classic stochastic-oversold rule, long only: buy when Stochastic %K (platform defaults 14,3,3) crosses back above 20 on H4 gold; fixed stop 2% below entry, fixed target 7% above (1:3.5), both % of entry. Source: backtrex.com/en/backtests/stocha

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
|stoch_oversold_gold_h4@v1|XAUUSD@H4|1Y|25|+0.90|+0.20..+1.60|2.8|n<100|
|stoch_oversold_gold_h4@v1|XAUUSD@H4|3Y|60|+0.50|+0.12..+0.87|2.0|n<100|
|stoch_oversold_gold_h4@v1|XAUUSD@H4|5Y|106|+0.26|-0.01..+0.52|1.4|OPEN|
|stoch_oversold_gold_h4@v1|XAUUSD@H4|10Y|209|+0.12|-0.05..+0.30|1.2|OPEN|
