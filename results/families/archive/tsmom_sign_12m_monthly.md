# FAMILY tsmom_sign_12m_monthly | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD, XTIUSD, NAS100, US500, GER40, EURUSD, GBPUSD, USDJPY. Time-series momentum of Moskowitz, Ooi & Pedersen (2012): at each month-end, go long if the trailing 12-month return of the instrument is positive and short if it is negative; hold until the sign flips the next month. 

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
|tsmom_sign_12m_monthly@v1|NAS100@H4|3Y|26|+0.22|+0.07..+0.37|3.0|n<100|
|tsmom_sign_12m_monthly@v1|US500@H4|3Y|26|+0.19|+0.03..+0.35|2.5|n<100|
|tsmom_sign_12m_monthly@v1|US500@H4|1Y|9|+0.17|-0.01..+0.35|4.3|n<100|
|tsmom_sign_12m_monthly@v1|NAS100@H4|1Y|9|+0.15|-0.11..+0.42|2.4|n<100|
|tsmom_sign_12m_monthly@v1|NAS100@H4|5Y|37|+0.14|+0.01..+0.26|2.0|n<100|
|tsmom_sign_12m_monthly@v1|XAUUSD@H4|1Y|10|+0.11|-0.36..+0.57|1.5|n<100|
|tsmom_sign_12m_monthly@v1|US500@H4|5Y|37|+0.10|-0.04..+0.24|1.6|n<100|
|tsmom_sign_12m_monthly@v1|EURUSD@H4|1Y|9|+0.08|-0.14..+0.29|1.7|n<100|
|tsmom_sign_12m_monthly@v1|USDJPY@H4|5Y|45|+0.08|-0.07..+0.22|1.4|n<100|
|tsmom_sign_12m_monthly@v1|GER40@H4|1Y|8|+0.07|-0.08..+0.22|2.1|n<100|
|tsmom_sign_12m_monthly@v1|XAUUSD@H4|3Y|28|+0.06|-0.15..+0.27|1.3|n<100|
|tsmom_sign_12m_monthly@v1|GER40@H4|3Y|24|+0.05|-0.13..+0.23|1.3|n<100|
|tsmom_sign_12m_monthly@v1|XTIUSD@H4|3Y|19|+0.04|-0.20..+0.29|1.2|n<100|
|tsmom_sign_12m_monthly@v1|EURUSD@H4|10Y|88|+0.02|-0.06..+0.11|1.1|n<100|
|tsmom_sign_12m_monthly@v1|USDJPY@H4|3Y|31|+0.02|-0.15..+0.20|1.1|n<100|
|tsmom_sign_12m_monthly@v1|EURUSD@H4|5Y|39|+0.02|-0.10..+0.14|1.1|n<100|
|tsmom_sign_12m_monthly@v1|XTIUSD@H4|10Y|76|+0.02|-0.10..+0.13|1.1|n<100|
|tsmom_sign_12m_monthly@v1|GER40@H4|5Y|34|+0.01|-0.14..+0.17|1.1|n<100|
|tsmom_sign_12m_monthly@v1|GBPUSD@H4|1Y|9|+0.01|-0.28..+0.30|1.1|n<100|
|tsmom_sign_12m_monthly@v1|NAS100@H4|10Y|85|0.00|-0.09..+0.09|1.0|n<100|
(+12 more → data/backtests.csv)
