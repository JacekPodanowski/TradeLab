# FAMILY ftse_event_day_auction_short | GENERAL | versions 1/10
[GENERAL] Works on: UK100. Short UK100 in the last cash hour on index-rebalancing event days (FTSE 100/STOXX third Friday of Mar/Jun/Sep/Dec; MSCI last business day of Feb/May/Aug/Nov), cover after the closing auction print. Source: KruegerAlgorithms index-rebalancing closing auction.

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
|ftse_event_day_auction_short@v1|UK100@M5|10Y|78|+0.28|+0.09..+0.48|1.9|n<100|
|ftse_event_day_auction_short@v1|UK100@M5|3Y|24|+0.21|-0.04..+0.47|2.0|n<100|
|ftse_event_day_auction_short@v1|UK100@M5|1Y|8|+0.20|-0.28..+0.68|2.0|n<100|
|ftse_event_day_auction_short@v1|UK100@M5|5Y|39|+0.14|-0.09..+0.37|1.5|n<100|
