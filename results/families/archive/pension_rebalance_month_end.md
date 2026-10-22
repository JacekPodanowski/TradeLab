# FAMILY pension_rebalance_month_end | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100, GER40, UK100, JP225 H1 with D1 context. On the third-last trading day of the month at 15:00 New York, sell the index when it rose more than 1.5% over the last 18 trading days, buy it when it fell more than 1.5%; out at 15:00 on the month's last trading day, a 1.5 d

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
|pension_rebalance_month_end@v1|GER40@H1|1Y|7|+0.21|-0.09..+0.50|3.9|n<100|
|pension_rebalance_month_end@v1|US500@H1|1Y|9|+0.17|-0.06..+0.39|3.0|n<100|
|pension_rebalance_month_end@v1|NAS100@H1|3Y|29|+0.08|-0.14..+0.29|1.3|n<100|
|pension_rebalance_month_end@v1|JP225@H1|10Y|78|+0.05|-0.07..+0.17|1.2|n<100|
|pension_rebalance_month_end@v1|JP225@H1|1Y|11|+0.01|-0.30..+0.32|1.0|n<100|
|pension_rebalance_month_end@v1|NAS100@H1|10Y|97|+0.01|-0.09..+0.11|1.0|n<100|
|pension_rebalance_month_end@v1|GER40@H1|10Y|89|+0.01|-0.09..+0.10|1.0|n<100|
|pension_rebalance_month_end@v1|GER40@H1|3Y|23|-0.01|-0.21..+0.20|1.0|n<100|
|pension_rebalance_month_end@v1|NAS100@H1|1Y|9|-0.02|-0.40..+0.37|0.9|n<100|
|pension_rebalance_month_end@v1|NAS100@H1|5Y|51|-0.02|-0.16..+0.13|0.9|n<100|
|pension_rebalance_month_end@v1|US500@H1|10Y|86|-0.02|-0.13..+0.09|0.9|n<100|
|pension_rebalance_month_end@v1|JP225@H1|3Y|26|-0.02|-0.22..+0.17|0.9|n<100|
|pension_rebalance_month_end@v1|UK100@H1|1Y|9|-0.03|-0.40..+0.33|0.9|n<100|
|pension_rebalance_month_end@v1|US500@H1|3Y|28|-0.04|-0.23..+0.15|0.9|n<100|
|pension_rebalance_month_end@v1|UK100@H1|10Y|75|-0.04|-0.15..+0.07|0.8|n<100|
|pension_rebalance_month_end@v1|GER40@H1|5Y|43|-0.04|-0.18..+0.10|0.8|n<100|
|pension_rebalance_month_end@v1|JP225@H1|5Y|41|-0.05|-0.20..+0.10|0.8|n<100|
|pension_rebalance_month_end@v1|US500@H1|5Y|47|-0.07|-0.20..+0.07|0.7|n<100|
|pension_rebalance_month_end@v1|UK100@H1|5Y|37|-0.20|-0.33..-0.06|0.3|n<100|
|pension_rebalance_month_end@v1|UK100@H1|3Y|24|-0.22|-0.39..-0.05|0.3|n<100|
