# FAMILY cta_month_turn_strong_year_f | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, US500, GER40, UK100, JP225, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD. From formation cta_month_turn_strong_year, the Lab's recipe for a formation whose interval is above 0 but not yet confirmed (formations/to_strategy.py).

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
|cta_month_turn_strong_year_f@v1|XTIUSD@H1|3Y|2|+0.21|-1.59..+2.01|6.4|n<100|
|cta_month_turn_strong_year_f@v1|XAUUSD@H1|5Y|32|+0.20|+0.05..+0.35|2.5|n<100|
|cta_month_turn_strong_year_f@v1|XAUUSD@H1|3Y|30|+0.19|+0.03..+0.35|2.3|n<100|
|cta_month_turn_strong_year_f@v1|USDJPY@H1|1Y|2|+0.18|-1.71..+2.08|4.0|n<100|
|cta_month_turn_strong_year_f@v1|XAUUSD@H1|10Y|55|+0.15|+0.03..+0.27|1.9|n<100|
|cta_month_turn_strong_year_f@v1|XAUUSD@H1|1Y|11|+0.13|-0.19..+0.45|1.7|n<100|
|cta_month_turn_strong_year_f@v1|NAS100@H1|10Y|68|+0.12|+0.01..+0.22|1.7|n<100|
|cta_month_turn_strong_year_f@v1|XTIUSD@H1|10Y|25|+0.08|-0.13..+0.28|1.4|n<100|
|cta_month_turn_strong_year_f@v1|NAS100@H1|5Y|36|+0.07|-0.09..+0.23|1.3|n<100|
|cta_month_turn_strong_year_f@v1|XAGUSD@H1|10Y|41|+0.07|-0.08..+0.21|1.3|n<100|
|cta_month_turn_strong_year_f@v1|USDCHF@H1|10Y|36|+0.06|-0.10..+0.23|1.3|n<100|
|cta_month_turn_strong_year_f@v1|UK100@H1|10Y|38|+0.05|-0.12..+0.22|1.2|n<100|
|cta_month_turn_strong_year_f@v1|USDCHF@H1|5Y|24|+0.05|-0.16..+0.26|1.2|n<100|
|cta_month_turn_strong_year_f@v1|XAGUSD@H1|1Y|9|+0.04|-0.30..+0.38|1.2|n<100|
|cta_month_turn_strong_year_f@v1|US500@H1|10Y|59|+0.04|-0.09..+0.16|1.2|n<100|
|cta_month_turn_strong_year_f@v1|JP225@H1|5Y|23|+0.03|-0.18..+0.25|1.1|n<100|
|cta_month_turn_strong_year_f@v1|JP225@H1|1Y|8|+0.03|-0.42..+0.48|1.1|n<100|
|cta_month_turn_strong_year_f@v1|GER40@H1|10Y|59|+0.03|-0.10..+0.15|1.1|n<100|
|cta_month_turn_strong_year_f@v1|JP225@H1|10Y|50|+0.02|-0.12..+0.16|1.1|n<100|
|cta_month_turn_strong_year_f@v1|JP225@H1|3Y|14|+0.02|-0.28..+0.32|1.1|n<100|
(+40 more → data/backtests.csv)
