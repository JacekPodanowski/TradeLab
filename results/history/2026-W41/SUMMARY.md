# SUMMARY 2026-10-06 W41 | DEMO | eq 998,667 (-0.13% 7d, -1,333 since start; base 1,000,000 demo) | open risk 0.00% | up 53.6%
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
|W-SLIP|NAS100|slippage 6.8077 avg (13.6x the cost model)|
|E-GAP|10-05 18:18|offline 9h58m, 0 positions, none|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|12|5|20|0.2x|0.62667|10|0.01|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|NAS100|13|0.9|1|0.9x|6.8077|0.5|0.06|
|USDJPY|7|0.001|0.003|0.3x|0.0011429|0.003|0.04|
|XAUUSD|10|0.06|0.15|0.4x|-0.288|0.1|0.01|
|XTIUSD|13|0.02|0.03|0.7x|0.0038462|0.02|0.02|

## BACKTESTS (backfill before the holdout; 187 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|squeeze_breakout@v1|NAS100@H1|3Y|45|+0.22|-0.08..+0.52|1.5|-7.7|n<100|
|squeeze_breakout@v1|XTIUSD@H1|3Y|64|+0.20|-0.02..+0.43|1.6|-4.6|n<100|
|ema_pullback@v1|XAUUSD@H1|1Y|106|+0.18|-0.02..+0.39|1.4|-7.8|OPEN|
|squeeze_breakout@v1|BTCUSD@H1|3Y|207|+0.15|+0.02..+0.28|1.4|-10.1|FAV|
|index_orb@v1|NAS100@M5|10Y|1687|+0.15|+0.06..+0.24|1.2|-47.2|FAV|
|index_orb@v1|NAS100@M5|5Y|868|+0.14|+0.02..+0.27|1.2|-26.1|FAV|
|ema_pullback@v1|XAUUSD@M30|1Y|143|+0.13|-0.05..+0.31|1.3|-10.7|OPEN|
|squeeze_breakout@v1|BTCUSD@H1|5Y|313|+0.13|+0.02..+0.23|1.3|-17.9|FAV|
|squeeze_breakout@v1|XTIUSD@M15|3Y|191|-0.28|-0.42..-0.14|0.6|-57.1|AVOID|
|squeeze_breakout@v1|GBPUSD@M15|1Y|48|-0.29|-0.58..+0.01|0.6|-18.2|n<100|
|london_breakout@v1|EURUSD@M5|1Y|72|-0.29|-0.49..-0.08|0.6|-21.6|n<100|
|ema_pullback@v1|XTIUSD@M15|1Y|294|-0.30|-0.41..-0.19|0.6|-98.7|AVOID|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-02|refused|rsi2_reversion@v1|-|no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0533 (105 tried in the family)|
|10-02|refused|rsi2_reversion@v1|-|no finding: best -M15 (timeframe): d +0.01R < 0.10 p=0.137 (116 tried in the family)|
|10-02|refused|squeeze_breakout@v1|-|no finding: best kc_mult 1.5→2.0: d +0.07R < 0.10 p=0.0505 (87 tried in the family)|
|10-02|refused|squeeze_breakout@v1|-|no finding: best min_squeeze_bars 6→3: d +0.01R < 0.10 p=0.399 (97 tried in the family)|
|10-02|refused|squeeze_breakout@v1|-|no finding: best min_squeeze_bars 6→3: d +0.06R < 0.10 p=0.0564 (107 tried in the family)|
|10-02|refused|squeeze_breakout@v1|-|no finding: best -M15 (timeframe): p 0.0173 > level 1.76e-05 (LORD++ test 118, 0 earlier discoveries) (118 tried in the |
|10-02|refused|squeeze_breakout@v1|-|no finding: best kc_mult 1.5→1.25: trades 132 of 305 < 60% (128 tried in the family)|
|10-02|refused|supertrend_adx@v1|-|no finding: best +adx_rising: trades 52 of 1095 < 60% (95 tried in the family)|
|10-02|refused|supertrend_adx@v1|-|no finding: best +adx_rising: d +0.09R < 0.10 p=0.225 (105 tried in the family)|
|10-02|refused|supertrend_adx@v1|-|no finding: best +adx_rising: trades 74 of 901 < 60% (115 tried in the family)|
|10-02|refused|supertrend_adx@v1|-|no finding: best +h4_trend_l: d +0.03R < 0.10 p=0.0134 (124 tried in the family)|
|10-02|refused|vwap_reversion@v1|-|no finding: best +h1_flat: d +0.03R < 0.10 p=0.0619 (44 tried in the family)|
|10-02|refused|vwap_reversion@v1|-|no finding: best time_exit 2h→1h: d +0.01R < 0.10 p=0.268 (51 tried in the family)|
|10-03|refused|index_orb@v1|-|no finding: best +with_prev_day_s: d +0.01R < 0.10 p=0.45 (21 tried in the family)|
|10-03|refused|london_breakout_au@v1|-|no finding: best +adx_min: d +0.05R < 0.10 p=0.0251 (27 tried in the family)|
(+85 more → data/evolver/events.jsonl)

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
trades 77 | E -0.20 | P/L -1,333 | best day +2.3R | worst -10.3R | gaps 75 (total 75h25m) | errors 60 (see HEALTH)
