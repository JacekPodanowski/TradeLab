# SUMMARY 2026-10-01 W40 | DEMO | eq 998,351 (-0.16% 7d, -1,649 since start; base 1,000,000 demo) | open risk 0.05% | up 58.4%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|rsi2_reversion@v1|★|12|58|-0.05|-1.13..+1.04|0.8|-2.8|-|0.05|n<100|
(N<10: 8 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|E-GAP|09-30 23:05|offline 10h01m, 7 positions, 7 closed offline (SL, TRAIL)|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|5|5|20|0.2x|-7.492|10|0.00|
|EURUSD|5|1e-05|2e-05|0.5x|3.2e-05|2e-05|0.07|
|GBPUSD|2|1.5e-05|4e-05|0.4x|5e-06|3e-05|0.05|
|NAS100|7|0.9|1|0.9x|-0.27143|0.5|0.01|
|USDJPY|6|0.001|0.003|0.3x|0.0015|0.003|0.04|
|XAUUSD|8|0.06|0.15|0.4x|-0.22875|0.1|0.01|
|XTIUSD|6|0.02|0.03|0.7x|-0.0016667|0.02|0.01|

## BACKTESTS (backfill before the holdout; 168 cells; best 8 / worst 4 by E, N≥30; iid CI)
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
|09-30|refused|pdh_pdl_sweep@v1|-|evidence (backfill IS): parent n=638, E -0.24 ±0.11R; needs ≥100 trades and ±≤0.10R|
|09-30|refused|rsi2_reversion@v1|-|no finding: best sl_atr 2.0→2.25 d +0.01R p=0.00654 (BH cut 0.00654 over 10 tried)|
|09-30|refused|squeeze_breakout@v1|-|evidence (IS): parent n=647, E -0.02 ±0.11R; needs ≥100 trades and ±≤0.10R|
|09-30|refused|supertrend_adx@v1|-|no finding: best +adx_rising d +0.28R p=0.0491 (BH cut 0 over 9 tried)|
|10-01|refused|vwap_reversion@v1|-|no finding: best +h1_flat d +0.11R p=0.000356 (BH cut 0.000356 over 7 tried)|
|10-01|refused|donchian_trend@v1|-|evidence (IS): parent n=1131, E -0.03 ±0.11R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|ema_pullback@v1|-|no finding: best sl_pad_atr 0.2→0.3 d +0.02R p=0.0279 (BH cut 0 over 22 tried)|
|10-01|refused|index_orb@v1|-|evidence (IS): parent n=121, E +0.06 ±0.37R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|intraday_momentum@v1|-|evidence (IS): parent n=389, E -0.09 ±0.14R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|london_breakout@v1|-|evidence (IS): parent n=398, E -0.12 ±0.13R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|london_breakout_au@v1|-|evidence (IS): parent n=158, E +0.04 ±0.23R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|pdh_pdl_sweep@v1|-|evidence (IS): parent n=662, E -0.24 ±0.11R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|rsi2_reversion@v1|-|no finding: best sl_atr 2.0→2.25 d +0.01R p=0.0026 (BH cut 0.00654 over 20 tried)|
|10-01|refused|squeeze_breakout@v1|-|evidence (IS): parent n=656, E -0.08 ±0.11R; needs ≥100 trades and ±≤0.10R|
|10-01|refused|supertrend_adx@v1|-|no finding: best +adx_rising d +0.17R p=0.132 (BH cut 0 over 18 tried)|
(+6 more → data/evolver/events.jsonl)

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-10-01T13:49

| value | now | tunes | owner's bounds |
|---|---|---|---|
| screen.evolver.halving.eta | 3 | auto | 2 .. 4 |
| screen.invert.flip.margin_r | 0.05 | - | 0 .. 0.3 |
| decide.evolver_parent.floor.n | 100 | - | 100 .. 1000 |
| decide.evolver_finding.paired.min_effect_r | 0.15 | - | 0.05 .. 0.3 |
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
trades 39 | E -0.44 | P/L -1,551 | best day -6.8R | worst -10.3R | gaps 6 (total 22h04m) | errors 36 (see HEALTH)
