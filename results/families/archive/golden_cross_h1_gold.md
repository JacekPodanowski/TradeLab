# FAMILY golden_cross_h1_gold | GENERAL | versions 1/10
[GENERAL] Works on: XAUUSD. Enter long on a cross of the 50-bar above the 200-bar simple average of the 1-hour closes; trade every hour of the 24-hour session and hold over weekends; exit on the opposite (death) cross. The source's surviving variant uses no stop and no target; the stop and target he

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
|golden_cross_h1_gold@v1|XAUUSD@H1|3Y|56|+0.17|-0.03..+0.36|1.5|n<100|
|golden_cross_h1_gold@v1|XAUUSD@H1|5Y|88|+0.16|+0.01..+0.32|1.5|n<100|
|golden_cross_h1_gold@v1|XAUUSD@H1|1Y|18|+0.10|-0.27..+0.47|1.3|n<100|
|golden_cross_h1_gold@v1|XAUUSD@H1|10Y|178|+0.03|-0.08..+0.14|1.1|OPEN|
