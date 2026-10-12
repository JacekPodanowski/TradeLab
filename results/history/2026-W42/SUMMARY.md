# SUMMARY 2026-10-12 W42 | DEMO | eq 998,452 (-0.02% 7d, -1,548 since start; base 1,000,000 demo) | open risk 0.03% | up 57.1%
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
|W-LOWN|index_orb@v1|3 trades in 13 days|
|W-LOWN|intraday_momentum@v1|4 trades in 13 days|
|W-LOWN|london_breakout@v1|0 trades in 13 days|
|W-LOWN|london_breakout_au@v1|0 trades in 13 days|
|W-LOWN|pdh_pdl_sweep@v1|5 trades in 13 days|
|W-LOWN|squeeze_breakout@v1|6 trades in 13 days|
|W-LOWN|vwap_reversion@v1|1 trades in 13 days|
|W-LOWN|zz_pending_check@v1|0 trades in 10 days|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|12|5|20|0.2x|0.62667|10|0.01|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|NAS100|16|0.9|1|0.9x|5.3625|0.5|0.05|
|USDJPY|7|0.001|0.003|0.3x|0.0011429|0.003|0.04|
|XAUUSD|10|0.06|0.15|0.4x|-0.288|0.1|0.01|
|XTIUSD|13|0.02|0.03|0.7x|0.0038462|0.02|0.02|

## BACKTESTS (backfill before the holdout; 1328 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.08|+0.20..+1.97|2.3|-18.4|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|5Y|32|+0.97|+0.09..+1.85|2.7|-5.3|n<100|
|nas100_monday_ny_long@v1|NAS100@M1|1Y|52|+0.82|-0.67..+2.31|1.9|-17.8|n<100|
|crypto_donchian_trend@v2|ETHUSD@H4|5Y|34|+0.75|+0.04..+1.46|2.6|-5.2|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|1Y|46|+0.75|-0.05..+1.55|2.1|-7.8|n<100|
|xrp_d1_bb_breakout@v1|XRPUSD@H4|5Y|36|+0.74|-0.30..+1.77|5.0|-3.2|n<100|
|xauusd_h4_donchian@v1|XAUUSD@H4|1Y|39|+0.70|+0.31..+1.08|2.7|-5.4|n<100|
|xauusd_h4_donchian@v4|XAUUSD@H4|1Y|39|+0.70|+0.31..+1.08|2.7|-5.4|n<100|
|xagusd_london_momentum_atr@v1|XAGUSD@M5|10Y|2246|-0.68|-0.71..-0.65|0.2|-1529.7|AVOID|
|xngusd_eia_pre_range_break@v1|XNGUSD@M15|3Y|135|-0.69|-0.82..-0.57|0.2|-93.8|AVOID|
|xngusd_eia_pre_range_break@v1|XNGUSD@M15|1Y|45|-0.72|-0.95..-0.50|0.2|-35.2|n<100|
|xngusd_eia_pre_range_break@v1|XNGUSD@M15|10Y|345|-0.75|-0.83..-0.67|0.2|-258.0|AVOID|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-11|refused|turtle_fixed_bracket@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|volatility_regime_momentum@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|xauusd_d1_regime_pullback@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|disc_nas100_h1_252699_up06_f@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|gold_day_session_trend@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|index_trend_hold@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|ger40_late_lunch_long@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|ger40_four_ema_long@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|ger40_ma_stack_rsi_engulf_long@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|ichimoku_silver_h1@v1|-|the base on train: 93 trades < 100|
|10-12|refused|h_turnaround_tuesday@v1|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|ger40_h1_dual_ma_long_trend@v3|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|ger40_four_ema_long@v2|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|golden_master@v5|-|no evolution: no step better on train, at full and half steps|
|10-12|refused|keltner_breakout@v1|-|no evolution: no step better on train, at full and half steps|
(+89 more → data/evolver/events.jsonl)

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
| decide.climb_base.floor.n | 100 | - | 100 .. 1000 |
| decide.climb_better.climb_score.z | 1 | - | 1 .. 2 |
| decide.climb_better.climb_score.year_share | 0.6 | - | 0.6 .. 0.8 |
| decide.climb_better.climb_score.cost_multiple | 1 | - | 1 .. 3 |
| decide.climb_better.climb_score.n | 100 | - | 100 .. 1000 |
| decide.climb_better_total.climb_better.z | 1 | - | 1 .. 2 |
| decide.climb_better_total.climb_better.year_share | 0.6 | - | 0.6 .. 0.8 |
| decide.switch_better.switch_score.z | 1.3 | - | 1 .. 2 |
| decide.switch_better.switch_score.cost_multiple | 1 | - | 1 .. 3 |
| decide.switch_better.switch_score.n | 100 | - | 100 .. 1000 |
| decide.climb_check.floor.n | 100 | - | 100 .. 1000 |
| decide.climb_noise.climb_noise.paths | 100 | - | 100 .. 1000 |
| decide.climb_noise.climb_noise.alpha | 0.02 | - | 0.01 .. 0.02 |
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
trades 3 | E -1.05 | P/L -306 | best day -1.1R | worst -2.1R | gaps 9 (total 70h51m) | errors 46 (see HEALTH)
