# FAMILY elder_ray_bull_bear_power | GENERAL | versions 1/10
[GENERAL] Works on: NAS100, XAUUSD, XTIUSD, US500. Elder Ray (Dr Alexander Elder): EMA(13) of close = consensus value. Bull Power = High - EMA, Bear Power = Low - EMA. Long when Bear Power is negative but rising (bears weakening) and EMA rising. Short when Bull Power is positive but falling (bulls w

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
|elder_ray_bull_bear_power@v1|NAS100@H1|1Y|29|+0.18|-0.26..+0.62|1.3|n<100|
|elder_ray_bull_bear_power@v1|NAS100@H1|3Y|89|+0.17|-0.07..+0.42|1.3|n<100|
|elder_ray_bull_bear_power@v1|NAS100@H1|5Y|151|+0.09|-0.09..+0.28|1.2|OPEN|
|elder_ray_bull_bear_power@v1|US500@H1|3Y|101|+0.09|-0.14..+0.32|1.2|OPEN|
|elder_ray_bull_bear_power@v1|XAUUSD@H1|3Y|117|+0.07|-0.13..+0.27|1.1|OPEN|
|elder_ray_bull_bear_power@v1|XAUUSD@H1|1Y|48|+0.06|-0.25..+0.36|1.1|n<100|
|elder_ray_bull_bear_power@v1|NAS100@H1|10Y|304|+0.03|-0.10..+0.15|1.0|OPEN|
|elder_ray_bull_bear_power@v1|US500@H1|1Y|36|+0.02|-0.36..+0.40|1.0|n<100|
|elder_ray_bull_bear_power@v1|US500@H1|5Y|158|+0.01|-0.17..+0.19|1.0|OPEN|
|elder_ray_bull_bear_power@v1|XAUUSD@H1|5Y|177|-0.03|-0.19..+0.13|0.9|OPEN|
|elder_ray_bull_bear_power@v1|XAUUSD@H1|10Y|366|-0.05|-0.16..+0.07|0.9|OPEN|
|elder_ray_bull_bear_power@v1|XTIUSD@H1|1Y|34|-0.08|-0.46..+0.31|0.9|n<100|
|elder_ray_bull_bear_power@v1|XTIUSD@H1|3Y|83|-0.10|-0.34..+0.14|0.9|n<100|
|elder_ray_bull_bear_power@v1|XTIUSD@H1|5Y|139|-0.12|-0.30..+0.06|0.8|OPEN|
|elder_ray_bull_bear_power@v1|XTIUSD@H1|10Y|255|-0.18|-0.31..-0.04|0.7|AVOID|
|elder_ray_bull_bear_power@v1|US500@H1|10Y|287|-0.23|-0.35..-0.11|0.7|AVOID|
