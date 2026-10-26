# FAMILY vwap_mean_reversion | GENERAL | versions 2/10
[GENERAL] Works on: NAS100, US500, XAUUSD. Fade price away from VWAP back to VWAP. Designed for liquid indices/futures; transfer to CFD with cost calibration. Source: spagnola-analytics/intraday-strategies/vwap_mr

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
|vwap_mean_reversion@v2|XAUUSD@M15|1Y|517|-0.10|-0.17..-0.04|0.8|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M15|3Y|1549|-0.12|-0.16..-0.08|0.8|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M5|1Y|518|-0.13|-0.20..-0.06|0.7|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M15|5Y|2585|-0.14|-0.17..-0.11|0.7|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M15|10Y|5171|-0.18|-0.20..-0.16|0.6|AVOID|
|vwap_mean_reversion@v2|NAS100@M15|1Y|516|-0.19|-0.24..-0.13|0.6|AVOID|
|vwap_mean_reversion@v2|NAS100@M15|5Y|2584|-0.21|-0.23..-0.18|0.5|AVOID|
|vwap_mean_reversion@v2|NAS100@M15|3Y|1546|-0.21|-0.24..-0.18|0.5|AVOID|
|vwap_mean_reversion@v2|NAS100@M5|1Y|517|-0.23|-0.29..-0.17|0.6|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M5|3Y|1556|-0.24|-0.28..-0.21|0.6|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M1|1Y|518|-0.30|-0.37..-0.23|0.5|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M5|5Y|2594|-0.30|-0.33..-0.28|0.5|AVOID|
|vwap_mean_reversion@v2|NAS100@M15|10Y|5164|-0.33|-0.35..-0.31|0.4|AVOID|
|vwap_mean_reversion@v2|US500@M15|1Y|516|-0.34|-0.39..-0.29|0.3|AVOID|
|vwap_mean_reversion@v2|NAS100@M5|3Y|1553|-0.36|-0.40..-0.33|0.4|AVOID|
|vwap_mean_reversion@v2|NAS100@M5|5Y|2592|-0.37|-0.40..-0.35|0.4|AVOID|
|vwap_mean_reversion@v2|XAUUSD@M5|10Y|5188|-0.38|-0.40..-0.36|0.4|AVOID|
|vwap_mean_reversion@v2|US500@M15|5Y|2586|-0.39|-0.42..-0.37|0.3|AVOID|
|vwap_mean_reversion@v2|US500@M15|3Y|1548|-0.41|-0.44..-0.39|0.2|AVOID|
|vwap_mean_reversion@v2|US500@M5|1Y|518|-0.47|-0.53..-0.42|0.2|AVOID|
(+16 more → data/backtests.csv)
