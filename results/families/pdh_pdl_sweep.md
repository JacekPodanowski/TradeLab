# FAMILY pdh_pdl_sweep | GENERAL | versions 1/10
[GENERAL] Works on: EURUSD, GBPUSD, XAUUSD, US30. Price trades beyond the previous day's low (high), triggering stops, then closes back inside on a reversal bar. Enter against the sweep, stop beyond the sweep extreme, 2R target. False-breakout / liquidity-sweep idea ("turtle soup").

## LINEAGE (live)
|variant|st|N|WR|E|CI|PF|DD|E30|v|
|pdh_pdl_sweep@v1|★|5|40|+0.15|-1.79..+2.08|1.2|-2.1|-|n<100|

## TRACKS (live, by E)
|variant|track|N|E|CI|v|
|pdh_pdl_sweep@v1|EURUSD@M15|1|+1.73|-|n<100|
|pdh_pdl_sweep@v1|XAUUSD@M5|2|+0.53|-9.31..+10.37|n<100|
|pdh_pdl_sweep@v1|XAUUSD@M15|1|-1.03|-|n<100|
|pdh_pdl_sweep@v1|GBPUSD@M15|1|-1.03|-|n<100|

## EXITS (live)
|variant|exit|N|avg R|
|pdh_pdl_sweep@v1|FLATTEN|1|+1.73|
|pdh_pdl_sweep@v1|SL|3|-1.03|
|pdh_pdl_sweep@v1|TP|1|+2.09|

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
|variant|N|E real|E bracket|E no-manage|SD real|SD bracket|SD no-manage|
|pdh_pdl_sweep@v1|5|+0.15|-0.41|-0.48|+1.62|+1.38|+1.23|

![equity](../charts/pdh_pdl_sweep_equity.svg) ![hours](../charts/pdh_pdl_sweep_hours.svg)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|pdh_pdl_sweep@v1|EURUSD@M15|1Y|141|-0.04|-0.21..+0.13|0.9|OPEN|
|pdh_pdl_sweep@v1|EURUSD@M15|3Y|448|-0.06|-0.15..+0.04|0.9|OPEN|
|pdh_pdl_sweep@v1|XAUUSD@M15|3Y|425|-0.08|-0.17..+0.02|0.9|OPEN|
|pdh_pdl_sweep@v1|GBPUSD@M15|3Y|508|-0.10|-0.19..-0.01|0.8|AVOID|
|pdh_pdl_sweep@v1|XAUUSD@M5|3Y|559|-0.10|-0.19..-0.02|0.8|AVOID|
|pdh_pdl_sweep@v1|XAUUSD@M15|1Y|129|-0.15|-0.32..+0.01|0.7|OPEN|
|pdh_pdl_sweep@v1|XAUUSD@M5|1Y|172|-0.16|-0.31..0.00|0.8|AVOID|
|pdh_pdl_sweep@v1|GBPUSD@M5|1Y|200|-0.16|-0.30..-0.02|0.7|AVOID|
|pdh_pdl_sweep@v1|GBPUSD@M15|1Y|162|-0.18|-0.34..-0.03|0.7|AVOID|
|pdh_pdl_sweep@v1|GBPUSD@M5|3Y|653|-0.19|-0.27..-0.11|0.7|AVOID|
|pdh_pdl_sweep@v1|EURUSD@M5|1Y|181|-0.24|-0.39..-0.10|0.6|AVOID|
|pdh_pdl_sweep@v1|EURUSD@M5|3Y|626|-0.24|-0.32..-0.16|0.6|AVOID|
