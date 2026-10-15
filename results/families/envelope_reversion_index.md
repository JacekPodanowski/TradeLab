# FAMILY envelope_reversion_index | GENERAL | versions 1/10
[GENERAL] Works on: US500, NAS100, GER40. Long-only mean reversion inside a long-term uptrend: when price closes below a moving-average envelope around the trend mean but is still above the 200-period trend MA, buy; exit when price closes back above the upper envelope. No fixed stop (the source runs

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
|envelope_reversion_index@v1|NAS100@H4|1Y|20|+0.27|+0.16..+0.38|6.8|n<100|
|envelope_reversion_index@v1|US500@H4|1Y|14|+0.17|-0.05..+0.39|2.3|n<100|
|envelope_reversion_index@v1|NAS100@H4|3Y|47|+0.15|+0.02..+0.29|1.9|n<100|
|envelope_reversion_index@v1|NAS100@H4|5Y|63|+0.10|-0.03..+0.22|1.5|n<100|
|envelope_reversion_index@v1|US500@H4|3Y|39|+0.06|-0.11..+0.24|1.3|n<100|
|envelope_reversion_index@v1|NAS100@H4|10Y|110|+0.06|-0.03..+0.16|1.3|OPEN|
|envelope_reversion_index@v1|GER40@H4|3Y|50|+0.05|-0.10..+0.20|1.2|n<100|
|envelope_reversion_index@v1|GER40@H4|10Y|128|+0.05|-0.04..+0.13|1.2|OPEN|
|envelope_reversion_index@v1|GER40@H4|5Y|75|+0.03|-0.09..+0.14|1.1|n<100|
|envelope_reversion_index@v1|US500@H4|5Y|55|+0.01|-0.14..+0.16|1.0|n<100|
|envelope_reversion_index@v1|US500@H4|10Y|104|-0.02|-0.12..+0.09|0.9|OPEN|
|envelope_reversion_index@v1|GER40@H4|1Y|19|-0.10|-0.36..+0.15|0.7|n<100|
