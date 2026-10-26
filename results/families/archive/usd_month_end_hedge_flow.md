# FAMILY usd_month_end_hedge_flow | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, AUDUSD, NZDUSD M15. On the month's last weekday, at 13:00 London: when US500 rose more than 0.5% over the last 21 daily bars, buy the pair (sell dollars); when it fell more than 0.5%, sell it. Out at 16:00 London (the WM/R fix); a stop of 0.6 daily ATR.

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
|usd_month_end_hedge_flow@v1|GBPUSD@M15|3Y|35|+0.20|+0.02..+0.37|2.4|n<100|
|usd_month_end_hedge_flow@v1|AUDUSD@M15|3Y|35|+0.19|+0.02..+0.37|2.1|n<100|
|usd_month_end_hedge_flow@v1|NZDUSD@M15|3Y|35|+0.15|-0.01..+0.32|1.9|n<100|
|usd_month_end_hedge_flow@v1|GBPUSD@M15|10Y|113|+0.10|-0.01..+0.21|1.4|OPEN|
|usd_month_end_hedge_flow@v1|AUDUSD@M15|5Y|58|+0.10|-0.04..+0.23|1.5|n<100|
|usd_month_end_hedge_flow@v1|GBPUSD@M15|1Y|11|+0.06|-0.32..+0.43|1.2|n<100|
|usd_month_end_hedge_flow@v1|NZDUSD@M15|5Y|58|+0.05|-0.09..+0.18|1.2|n<100|
|usd_month_end_hedge_flow@v1|EURUSD@M15|3Y|35|+0.04|-0.14..+0.22|1.2|n<100|
|usd_month_end_hedge_flow@v1|AUDUSD@M15|10Y|113|+0.04|-0.05..+0.13|1.2|OPEN|
|usd_month_end_hedge_flow@v1|NZDUSD@M15|10Y|113|+0.03|-0.06..+0.12|1.1|OPEN|
|usd_month_end_hedge_flow@v1|AUDUSD@M15|1Y|11|0.00|-0.35..+0.34|1.0|n<100|
|usd_month_end_hedge_flow@v1|GBPUSD@M15|5Y|58|-0.01|-0.16..+0.14|1.0|n<100|
|usd_month_end_hedge_flow@v1|EURUSD@M15|10Y|113|-0.04|-0.15..+0.07|0.9|OPEN|
|usd_month_end_hedge_flow@v1|NZDUSD@M15|1Y|11|-0.10|-0.42..+0.23|0.7|n<100|
|usd_month_end_hedge_flow@v1|EURUSD@M15|5Y|58|-0.12|-0.27..+0.02|0.6|n<100|
|usd_month_end_hedge_flow@v1|EURUSD@M15|1Y|11|-0.22|-0.53..+0.08|0.4|n<100|
