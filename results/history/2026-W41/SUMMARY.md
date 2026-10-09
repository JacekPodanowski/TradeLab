# SUMMARY 2026-10-09 W41 | DEMO | eq 998,361 (-0.01% 7d, -1,639 since start; base 1,000,000 demo) | open risk 0.00% | up 45.7%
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

## BACKTESTS (backfill before the holdout; 612 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|d1_breakout_55_h4@v1|BTCUSD@H4|10Y|44|+1.35|-0.64..+3.33|2.7|-11.0|n<100|
|d1_breakout_55_h4@v1|XTIUSD@H4|10Y|36|+0.51|-0.27..+1.28|2.0|-7.3|n<100|
|d1_breakout_55_h4@v1|ETHUSD@H4|10Y|39|+0.48|-0.83..+1.78|1.6|-18.2|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|3Y|75|+0.45|+0.03..+0.87|1.9|-9.5|n<100|
|tsmom_12m@v1|XAUUSD@H4|3Y|34|+0.36|+0.03..+0.68|2.3|-3.6|n<100|
|tsmom_12m@v2|XAUUSD@H4|3Y|34|+0.36|+0.03..+0.68|2.3|-3.6|n<100|
|supertrend_ema200_trend@v3|XAUUSD@H1|5Y|118|+0.32|+0.03..+0.62|1.6|-9.5|FAV|
|supertrend_ema200_trend@v1|XAUUSD@H4|3Y|57|+0.32|+0.07..+0.56|2.4|-3.0|n<100|
|d1_breakout_55_h4@v1|USDCAD@H4|10Y|52|-0.45|-0.71..-0.18|0.4|-23.3|n<100|
|sr_trend_bounce@v1|XTIUSD@M15|1Y|446|-0.46|-0.55..-0.37|0.4|-214.1|AVOID|
|sr_trend_bounce@v1|BTCUSD@M15|10Y|3465|-0.47|-0.50..-0.44|0.4|-1656.2|AVOID|
|d1_breakout_55_h4@v1|AUDUSD@H4|5Y|31|-0.58|-0.85..-0.31|0.2|-20.7|n<100|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-06|refused|nas100_orb_retrace@v1|-|no finding: best break_frac 0.25→0.0: p 0.136 > level 6.92e-05 (LORD++ test 30, 0 earlier discoveries) (30 tried in the |
|10-06|refused|nas100_overnight_drift@v1|-|no finding: best sl_atr 1.0→0.5: d +0.00R < 0.10 p=0.395 (12 tried in the family)|
|10-06|refused|tsmom_12m@v1|-|no finding: best sl_atr 3.0→2.5: d -0.02R < 0.10 p=0.676 (14 tried in the family)|
|10-06|refused|xauusd_asia_drift@v1|-|no finding: best sl_atr 3.0→4.0: d +0.02R < 0.10 p=0.124 (10 tried in the family)|
|10-06|refused|london_breakout_au@v1|-|no finding: best +adx_min: d +0.05R < 0.10 p=0.0251 (67 tried in the family)|
|10-06|refused|fx_ema_cross_daily_trend@v1|-|no finding: best tp_atr 3.0→2.0: d +0.01R < 0.10 p=0.444 (18 tried in the family)|
|10-06|refused|supertrend_ema200_trend@v1|-|no finding: best st_mult 3.0→5.0: d +0.07R < 0.10 p=0.179 (4 tried in the family)|
|10-06|refused|supertrend_ema200_trend@v1|-|no finding: best st_mult 3.0→5.0: d +0.07R < 0.10 p=0.24 (8 tried in the family)|
|10-06|refused|supertrend_ema200_trend@v1|-|no finding: best st_mult 3.0→2.0: d +0.09R < 0.10 p=0.0562 (12 tried in the family)|
|10-07|refused|ger40_orb@v1|-|no finding: best min_bar_atr 0.05→0.15: trades 147 of 533 < 60% (14 tried in the family)|
|10-07|refused|supertrend_ema200_trend@v2|-|no finding: best st_len 10→20: d +0.05R < 0.10 p=0.0424 (16 tried in the family)|
|10-07|refused|supertrend_ema200_trend@v2|-|no finding: best st_len 10→20: d +0.06R < 0.10 p=0.125 (20 tried in the family)|
|10-07|refused|supertrend_ema200_trend@v2|-|no finding: best st_mult 3.0→5.0: d +0.04R < 0.10 p=0.361 (24 tried in the family)|
|10-07|refused|d1_breakout_55_h4|-|TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|10-07|refused|supertrend_h1_siblings|-|TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited|
(+51 more → data/evolver/events.jsonl)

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
trades 34 | E -0.04 | P/L -115 | best day +2.7R | worst -2.1R | gaps 73 (total 69h02m) | errors 26 (see HEALTH)
