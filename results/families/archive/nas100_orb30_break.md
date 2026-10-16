# FAMILY nas100_orb30_break | GENERAL | versions 1/10
[GENERAL] Works on: NAS100. index_orb's opening-order-imbalance edge (+0.15R a trade, 1,687 trades on 10 years after costs, results/BACKFILL.md), rebuilt to survive real fills. The cost stress jobs show index_orb is cost-fragile: its 5-minute-bar stop is small, so 2 points of slippage a fill cut its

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
|nas100_orb30_break@v1|NAS100@M5|5Y|1155|+0.06|0.00..+0.12|1.1|FAV|
|nas100_orb30_break@v1|NAS100@M5|3Y|694|+0.05|-0.03..+0.13|1.1|OPEN|
|nas100_orb30_break@v1|NAS100@M5|1Y|228|+0.04|-0.10..+0.18|1.1|OPEN|
|nas100_orb30_break@v1|NAS100@M5|10Y|2276|-0.03|-0.07..+0.02|1.0|OPEN|
