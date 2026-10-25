# FAMILY ftse_rebalance_auction_short_wide | GENERAL | versions 1/10
[GENERAL] Works on: UK100, GER40. Forced-flow short on FTSE 100 index rebalance days. On the third Friday of March, June, September and December (the FTSE 100 and STOXX quarterly review effective date) passive index funds trade the change in the closing auction, so the index falls into the print: se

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
|ftse_rebalance_auction_short_wide@v1|UK100@M5|1Y|4|+0.55|-0.77..+1.87|3.1|n<100|
|ftse_rebalance_auction_short_wide@v1|UK100@M5|3Y|12|+0.46|-0.07..+1.00|2.7|n<100|
|ftse_rebalance_auction_short_wide@v1|UK100@M5|5Y|20|+0.31|-0.15..+0.76|1.8|n<100|
|ftse_rebalance_auction_short_wide@v1|UK100@M5|10Y|40|+0.09|-0.24..+0.42|1.2|n<100|
|ftse_rebalance_auction_short_wide@v1|GER40@M5|3Y|12|-0.09|-0.65..+0.47|0.8|n<100|
|ftse_rebalance_auction_short_wide@v1|GER40@M5|10Y|40|-0.24|-0.50..+0.01|0.6|n<100|
|ftse_rebalance_auction_short_wide@v1|GER40@M5|5Y|20|-0.26|-0.66..+0.13|0.6|n<100|
|ftse_rebalance_auction_short_wide@v1|GER40@M5|1Y|4|-0.49|-1.36..+0.38|0.2|n<100|
