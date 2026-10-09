# SUMMARY 2026-10-09 W41 | DEMO | eq 998,361 (-0.05% 7d, -1,639 since start; base 1,000,000 demo) | open risk 0.00% | up 34.2%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 6 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-SLIP|NAS100|slippage 5.3625 avg (10.7x the cost model)|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|12|5|20|0.2x|0.62667|10|0.01|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|NAS100|16|0.9|1|0.9x|5.3625|0.5|0.05|
|USDJPY|7|0.001|0.003|0.3x|0.0011429|0.003|0.04|
|XAUUSD|10|0.06|0.15|0.4x|-0.288|0.1|0.01|
|XTIUSD|13|0.02|0.03|0.7x|0.0038462|0.02|0.02|

## BACKTESTS (backfill before the holdout; 756 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|d1_breakout_55_h4@v1|BTCUSD@H4|10Y|44|+1.35|-0.64..+3.33|2.7|-11.0|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.07|+0.19..+1.96|2.3|-18.4|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|1Y|46|+0.74|-0.05..+1.54|2.0|-7.8|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|1Y|39|+0.69|+0.31..+1.08|2.7|-5.4|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|3Y|249|+0.64|+0.17..+1.11|1.7|-41.0|FAV|
|xauusd_h4_donchian@v1|XAUUSD@H4|3Y|103|+0.51|+0.27..+0.75|2.0|-5.4|FAV|
|d1_breakout_55_h4@v1|XTIUSD@H4|10Y|36|+0.51|-0.27..+1.28|2.0|-7.3|n<100|
|d1_breakout_55_h4@v1|ETHUSD@H4|10Y|39|+0.48|-0.83..+1.78|1.6|-18.2|n<100|
|sr_trend_bounce@v1|BTCUSD@M15|10Y|3465|-0.47|-0.50..-0.44|0.4|-1656.2|AVOID|
|xagusd_three_high_fade@v1|XAGUSD@H1|10Y|7946|-0.48|-0.49..-0.47|0.1|-3833.1|AVOID|
|elder_impulse@v1|NAS100@H4|1Y|38|-0.55|-0.82..-0.28|0.3|-22.2|n<100|
|d1_breakout_55_h4@v1|AUDUSD@H4|5Y|31|-0.58|-0.85..-0.31|0.2|-20.7|n<100|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-09|refused|fx_ema_cross_daily_trend@v1|-|no finding: best tp_atr 3.0→2.0: d +0.01R < 0.10 p=0.444 (27 tried in the family)|
|10-09|refused|nas100_orb30_break@v1|-|no finding: best min_range_atr 0.15→0.4: d +0.10R < 0.10 p=0.0804 (39 tried in the family)|
|10-09|refused|tsmom_12m@v1|-|no finding: best sl_atr 3.0→2.0: d -0.02R < 0.10 p=0.62 (21 tried in the family)|
|10-09|refused|xauusd_asia_drift@v1|-|no finding: best sl_atr 3.0→4.0: d +0.02R < 0.10 p=0.124 (15 tried in the family)|
|10-09|refused|ger40_orb@v1|-|no finding: best min_bar_atr 0.05→0.15: trades 147 of 533 < 60% (28 tried in the family)|
|10-09|refused|supertrend_ema200_trend@v2|-|no finding: best st_len 10→20: d +0.05R < 0.10 p=0.0424 (38 tried in the family)|
|10-09|refused|index_orb@v2|-|no finding: best min_bar_atr 0.05→0.2: d +0.08R < 0.10 p=0.354 (81 tried in the family)|
|10-09|refused|supertrend_ema200_trend@v2|-|no finding: best st_len 10→20: d +0.06R < 0.10 p=0.125 (48 tried in the family)|
|10-09|refused|supertrend_ema200_trend@v2|-|no finding: best st_mult 3.0→5.0: d +0.04R < 0.10 p=0.361 (58 tried in the family)|
|10-09|refused|orb_dynamic_range@v1|-|no finding: best rr 2.0→4.0: d +0.04R < 0.10 p=0.0507 (11 tried in the family)|
|10-09|refused|ichimoku_intraday@v1|-|no finding: best -XAUUSD@M15: d +0.03R < 0.10 p=0.00568 (10 tried in the family)|
|10-09|refused|nas100_midday_long@v1|-|no finding: best sl_atr 3.0→4.0: d +0.00R < 0.10 p=0.33 (6 tried in the family)|
|10-09|refused|opening_range_breakout@v1|-|no finding: best target_r 0.5→1.5: d +0.00R < 0.10 p=1 (11 tried in the family)|
|10-09|refused|ema200_adx_gold_cross@v1|-|no finding: best sl_atr 1.25→1.05: d +0.05R < 0.10 p=0.0228 (28 tried in the family)|
|10-09|refused|xauusd_h4_donchian@v1|-|no finding: best sl_atr 2.0→2.5: d +0.08R < 0.10 p=0.28 (13 tried in the family)|
(+58 more → data/evolver/events.jsonl)

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-10-09T12:22

| value | now | tunes | owner's bounds |
|---|---|---|---|
| screen.evolver.halving.eta | 4 | auto (tuned) | 2 .. 4 |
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

Moves:
- 2026-10-09 screen.evolver.halving.eta 3→4.0: tighten: yield 0% < 10%

Held last run:
- decide.evolver_finding.online_fdr.alpha: 0 forward outcomes since the last move (needs 10)

## ACCOUNT 7d
trades 19 | E -0.19 | P/L -321 | best day +0.7R | worst -2.1R | gaps 76 (total 109h47m) | errors 28 (see HEALTH)
