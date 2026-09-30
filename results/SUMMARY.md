# SUMMARY 2026-09-30 W40 | DEMO | eq 999,713 (-0.03% 7d, -287 since start; base 1,000,000 demo) | open risk 0.12% | up 62.3%
LEGEND N=trades WR=win% E=avg R/trade CI=95% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
(N<10: 4 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|E-GAP|09-29 22:20|offline 11h49m, 1 positions, 1 resumed|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|1|12.5|20|0.6x|-3.68|10|0.01|
|EURUSD|3|1e-05|2e-05|0.5x|1e-05|2e-05|0.06|
|GBPUSD|1|2e-05|4e-05|0.5x|0|3e-05|0.06|
|USDJPY|2|0.0015|0.003|0.5x|0.0005|0.003|0.04|
|XAUUSD|5|0.06|0.15|0.4x|-0.148|0.1|0.02|
|XTIUSD|1|0.02|0.03|0.7x|-0.01|0.02|0.01|

## BACKTESTS (backfill before the holdout; 190 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|ema_pullback@v1|XAUUSD@M30|1Y|141|+0.20|-0.01..+0.41|1.4|-10.6|OPEN|
|ema_pullback@v1|XAUUSD@H1|1Y|99|+0.19|-0.05..+0.43|1.4|-7.7|n<100|
|squeeze_breakout@v1|NAS100@H1|3Y|44|+0.18|-0.17..+0.54|1.4|-7.7|n<100|
|squeeze_breakout@v1|NAS100@M15|1Y|73|+0.17|-0.15..+0.49|1.3|-10.8|n<100|
|squeeze_breakout@v1|BTCUSD@H1|1Y|72|+0.17|-0.11..+0.44|1.4|-6.6|n<100|
|index_orb@v1|NAS100@M5|10Y|1681|+0.16|+0.05..+0.27|1.2|-47.2|FAV|
|squeeze_breakout@v1|BTCUSD@H1|3Y|207|+0.14|-0.01..+0.30|1.4|-12.3|OPEN|
|index_orb@v1|NAS100@M5|5Y|871|+0.14|0.00..+0.29|1.2|-26.1|OPEN|
|pdh_pdl_sweep@v1|EURUSD@M5|1Y|177|-0.28|-0.46..-0.11|0.6|-59.7|AVOID|
|ema_pullback@v1|XTIUSD@M15|3Y|828|-0.29|-0.37..-0.21|0.6|-240.4|AVOID|
|squeeze_breakout@v1|GBPUSD@M15|1Y|53|-0.31|-0.64..+0.02|0.6|-18.2|n<100|
|ema_pullback@v1|XTIUSD@M15|1Y|293|-0.33|-0.46..-0.20|0.5|-98.5|AVOID|

## EVOLUTION 7d
|when |event    |variant|change|why|
|09-30|refused|donchian_trend@v1|-|evidence (backfill IS): parent n=1129, E -0.02 ±0.11R; needs ≥100 trades and ±≤0.10R|

## ACCOUNT 7d
trades 13 | E -0.32 | P/L -336 | best day -4.1R | worst -4.1R | gaps 5 (total 12h03m) | errors 35 (see HEALTH)
