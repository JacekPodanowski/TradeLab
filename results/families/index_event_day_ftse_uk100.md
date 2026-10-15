# FAMILY index_event_day_ftse_uk100 | GENERAL | versions 1/10
[GENERAL] Works on: UK100. Index trackers must trade composition changes in the closing auction, so on a quarterly FTSE 100 / STOXX review event day (third Friday of March, June, September, December) the index tends to give way into the print. Short UK100 in the last cash hour (Europe/London, entry 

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
|index_event_day_ftse_uk100@v1|UK100@M5|3Y|12|-0.10|-0.62..+0.42|0.8|n<100|
|index_event_day_ftse_uk100@v1|UK100@M15|10Y|40|-0.11|-0.36..+0.14|0.8|n<100|
|index_event_day_ftse_uk100@v1|UK100@M15|5Y|20|-0.12|-0.48..+0.24|0.8|n<100|
|index_event_day_ftse_uk100@v1|UK100@M5|1Y|4|-0.13|-1.38..+1.11|0.7|n<100|
|index_event_day_ftse_uk100@v1|UK100@M15|1Y|4|-0.14|-1.36..+1.08|0.7|n<100|
|index_event_day_ftse_uk100@v1|UK100@M15|3Y|12|-0.17|-0.63..+0.29|0.7|n<100|
|index_event_day_ftse_uk100@v1|UK100@M5|10Y|40|-0.20|-0.46..+0.06|0.7|n<100|
|index_event_day_ftse_uk100@v1|UK100@M5|5Y|20|-0.28|-0.66..+0.09|0.6|n<100|
