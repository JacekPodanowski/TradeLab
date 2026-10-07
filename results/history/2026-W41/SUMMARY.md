# SUMMARY 2026-10-07 W41 | DEMO | eq 998,560 (-0.14% 7d, -1,440 since start; base 1,000,000 demo) | open risk 0.00% | up 56.9%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 5 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-SLIP|NAS100|slippage 6.2786 avg (12.6x the cost model)|
|E-GAP|10-06 18:12|offline 0h48m, 0 positions, none|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|12|5|20|0.2x|0.62667|10|0.01|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|NAS100|14|0.9|1|0.9x|6.2786|0.5|0.06|
|USDJPY|7|0.001|0.003|0.3x|0.0011429|0.003|0.04|
|XAUUSD|10|0.06|0.15|0.4x|-0.288|0.1|0.01|
|XTIUSD|13|0.02|0.03|0.7x|0.0038462|0.02|0.02|

## BACKTESTS (backfill before the holdout; 412 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|tsmom_12m@v1|XAUUSD@H4|3Y|34|+0.36|+0.03..+0.68|2.3|-3.6|n<100|
|supertrend_ema200_trend@v1|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|-3.0|n<100|
|tsmom_12m@v1|USDJPY@H4|5Y|59|+0.25|+0.02..+0.48|1.8|-5.0|n<100|
|squeeze_breakout@v1|NAS100@H1|3Y|45|+0.22|-0.08..+0.52|1.5|-7.7|n<100|
|squeeze_breakout@v1|XTIUSD@H1|3Y|64|+0.20|-0.02..+0.43|1.6|-4.6|n<100|
|tsmom_12m@v1|XAUUSD@H4|5Y|57|+0.19|-0.04..+0.42|1.6|-7.6|n<100|
|ema_pullback@v1|XAUUSD@H1|1Y|106|+0.18|-0.02..+0.39|1.4|-7.8|OPEN|
|us_open_orb@v1|XAUUSD@M5|1Y|120|+0.17|-0.24..+0.58|1.2|-21.6|OPEN|
|sr_trend_bounce@v1|XTIUSD@M15|10Y|3861|-0.44|-0.47..-0.42|0.4|-1725.0|AVOID|
|sr_trend_bounce@v1|XTIUSD@M15|3Y|1356|-0.45|-0.50..-0.40|0.4|-618.2|AVOID|
|sr_trend_bounce@v1|XTIUSD@M15|1Y|446|-0.46|-0.55..-0.37|0.4|-214.1|AVOID|
|sr_trend_bounce@v1|BTCUSD@M15|10Y|3465|-0.47|-0.50..-0.44|0.4|-1656.2|AVOID|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-06|refused|tsmom_12m@v1|-|no finding: best sl_atr 3.0→2.5: d -0.02R < 0.10 p=0.676 (7 tried in the family)|
|10-06|refused|xauusd_asia_drift@v1|-|no finding: best sl_atr 3.0→4.0: d +0.02R < 0.10 p=0.124 (5 tried in the family)|
|10-06|refused|london_breakout_au@v1|-|no finding: best +adx_min: d +0.05R < 0.10 p=0.0251 (47 tried in the family)|
|10-06|refused|fx_ema_cross_daily_trend@v1|-|no finding: best tp_atr 3.0→2.0: d +0.01R < 0.10 p=0.444 (9 tried in the family)|
|10-06|refused|index_orb@v1|-|no finding: best min_bar_atr 0.05→0.2: d +0.09R < 0.10 p=0.34 (49 tried in the family)|
|10-06|refused|nas100_orb30_break@v1|-|no finding: best min_range_atr 0.15→0.4: d +0.10R < 0.10 p=0.0804 (26 tried in the family)|
|10-06|refused|nas100_orb_retrace@v1|-|no finding: best break_frac 0.25→0.0: p 0.136 > level 6.92e-05 (LORD++ test 30, 0 earlier discoveries) (30 tried in the |
|10-06|refused|nas100_overnight_drift@v1|-|no finding: best sl_atr 1.0→0.5: d +0.00R < 0.10 p=0.395 (12 tried in the family)|
|10-06|refused|tsmom_12m@v1|-|no finding: best sl_atr 3.0→2.5: d -0.02R < 0.10 p=0.676 (14 tried in the family)|
|10-06|refused|xauusd_asia_drift@v1|-|no finding: best sl_atr 3.0→4.0: d +0.02R < 0.10 p=0.124 (10 tried in the family)|
|10-06|refused|london_breakout_au@v1|-|no finding: best +adx_min: d +0.05R < 0.10 p=0.0251 (67 tried in the family)|
|10-06|refused|fx_ema_cross_daily_trend@v1|-|no finding: best tp_atr 3.0→2.0: d +0.01R < 0.10 p=0.444 (18 tried in the family)|
|10-06|refused|supertrend_ema200_trend@v1|-|no finding: best st_mult 3.0→5.0: d +0.07R < 0.10 p=0.179 (4 tried in the family)|
|10-06|refused|supertrend_ema200_trend@v1|-|no finding: best st_mult 3.0→5.0: d +0.07R < 0.10 p=0.24 (8 tried in the family)|
|10-06|refused|supertrend_ema200_trend@v1|-|no finding: best st_mult 3.0→2.0: d +0.09R < 0.10 p=0.0562 (12 tried in the family)|
(+104 more → data/evolver/events.jsonl)

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-10-01T13:49

| value | now | tunes | owner's bounds |
|---|---|---|---|
| screen.evolver.halving.eta | 3 | auto | 2 .. 4 |
| screen.invert.flip.margin_r | 0.05 | - | 0 .. 0.3 |
| decide.evolver_parent.floor.n | 100 | - | 100 .. 1000 |
| decide.evolver_finding.paired.min_effect_r | 0.1 | - | 0.05 .. 0.3 |
| decide.evolver_finding.ratio.min | 0.6 | - | 0.5 .. 0.9 |
| decide.evolver_finding.online_fdr.alpha | 0.1 | auto | 0.05 .. 0.2 |
| decide.evolver_oos.oos.min_e_improvement_r | 0.05 | - | 0 .. 0.2 |
| decide.evolver_oos.oos.min_trade_ratio | 0.6 | - | 0.5 .. 0.9 |
| decide.evolver_oos.oos.max_dd_worsening | 0.2 | - | 0 .. 0.5 |
| decide.evolver_oos.folds.k | 2 | - | 2 .. 3 |
| decide.formation.floor.n | 100 | - | 100 .. 1000 |
| decide.formation.bh.q | 0.1 | - | 0.05 .. 0.2 |
| commit.promote.floor.n | 100 | - | 100 .. 1000 |
| commit.retire.floor.n | 30 | - | 30 .. 100 |
| commit.holdout.dsr.min | 0.95 | - | 0.9 .. 0.99 |
| commit.holdout.pbo.max | 0.2 | - | 0.05 .. 0.3 |

Held last run:
- screen.evolver.halving.eta: 0 screened-in candidates since the last move (needs 20)
- decide.evolver_finding.online_fdr.alpha: 0 forward outcomes since the last move (needs 10)

## ACCOUNT 7d
trades 77 | E -0.20 | P/L -1,374 | best day +2.3R | worst -9.1R | gaps 75 (total 67h01m) | errors 48 (see HEALTH)
