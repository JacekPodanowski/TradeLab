# SUMMARY 2026-10-18 W42 | DEMO | eq 999,815 (+0.15% 7d, -185 since start; base 1,000,000 demo) | open risk 0.04% | up 99.0%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 14 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-SLIP|NAS100|slippage 3.9048 avg (7.8x the cost model)|
|W-LOWN|index_orb@v1|3 trades in 19 days|
|W-LOWN|index_orb@v2|4 trades in 11 days|
|W-LOWN|intraday_momentum@v1|4 trades in 19 days|
|W-LOWN|london_breakout@v1|0 trades in 19 days|
|W-LOWN|london_breakout_au@v1|0 trades in 19 days|
|W-LOWN|pdh_pdl_sweep@v1|5 trades in 19 days|
|W-LOWN|squeeze_breakout@v1|6 trades in 19 days|
|W-LOWN|supertrend_ema200_trend@v2|0 trades in 11 days|
|W-LOWN|vwap_reversion@v1|1 trades in 19 days|
|W-LOWN|zz_pending_check@v1|0 trades in 16 days|
|E-GAP|10-18 15:48|offline 0h37m, 5 positions, 5 resumed|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days; by order type and hour → COSTS.md)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|19|5|20|0.2x|-1.7437|10|0.01|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|GER40|3|0.5|1.2|0.4x|0.33333|0.6|0.01|
|NAS100|21|0.9|1|0.9x|3.9048|0.5|0.04|
|USDJPY|7|0.001|0.003|0.3x|0.0011429|0.003|0.04|
|XAUUSD|13|0.06|0.15|0.4x|-0.20462|0.1|0.01|
|XTIUSD|13|0.02|0.03|0.7x|0.0038462|0.02|0.02|

## BACKTESTS (backfill before the holdout; 3533 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|keltner_breakout@v12|BTCUSD@H4|3Y|35|+1.20|+0.45..+1.94|3.8|-3.6|n<100|
|keltner_breakout@v12|BTCUSD@H4|5Y|36|+1.15|+0.42..+1.88|3.7|-3.6|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.08|+0.20..+1.97|2.3|-18.4|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|5Y|32|+0.97|+0.09..+1.85|2.7|-5.3|n<100|
|ichimoku_tk_cloud@v2|XAUUSD@H1|1Y|60|+0.95|+0.37..+1.53|2.8|-4.9|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|10Y|72|+0.94|-0.65..+2.53|2.7|-11.2|n<100|
|concretum_donchian_trend_wide@v1|XAUUSD@H4|10Y|33|+0.85|-0.70..+2.40|2.0|-14.9|n<100|
|keltner_breakout@v5|XAUUSD@H1|1Y|89|+0.83|+0.38..+1.29|2.8|-8.2|n<100|
|ichimoku_cloud_confluence@v1|XAUUSD@H1|1Y|98|-0.81|-1.13..-0.50|0.3|-79.7|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|3Y|32|-1.38|-1.51..-1.24|0.0|-44.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|5Y|32|-1.38|-1.51..-1.24|0.0|-44.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|10Y|35|-1.40|-1.53..-1.27|0.0|-49.0|n<100|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-16|refused|fx_carry_calm@v1|-|too few trades to check (each evolution under 100 on check)|
|10-16|refused|crypto_weekend_monday_continuation_f@v1|-|no evolution: no step better on train, at full and half steps|
|10-16|refused|keltner_breakout@v8|-|no evolution: no step better on train, at full and half steps|
|10-16|refused|keltner_breakout@v6|-|no evolution: no step better on train, at full and half steps|
|10-17|refused|h_ichimoku_tk_cloud@v1|-|the climb finds as much on shuffled prices: gain +1.430R a trade; 2 of 77 shuffled paths at least as good (best +5.318),|
|10-17|refused|nas100_macd_session@v2|-|too few trades to check (each evolution under 100 on check)|
|10-18|refused|nas100_macd_session@v3|-|no evolution: no step better on train, at full and half steps|
|10-18|refused|xauusd_h4_donchian@v7|-|the base on train: 65 trades < 100|
|10-18|refused|xauusd_h4_breakout_ema@v3|-|the base on train: 72 trades < 100|
|10-18|refused|nas100_macd_session@v4|-|the climb finds as much on shuffled prices: gain +2.232R a trade; 2 of 2 shuffled paths at least as good (best +3.316), |
|10-18|refused|cta_month_turn_strong_year_f@v1|-|no evolution holds on check: at least the base's score there, on a total above 0|
|10-18|refused|concretum_donchian_trend_wide@v1|-|no evolution: no step better on train, at full and half steps|
|10-18|refused|apex_180d_breakout_wide@v1|-|no evolution holds on check: at least the base's score there, on a total above 0|
|10-18|refused|xrp_d1_bb_breakout_wide@v1|-|no evolution: no step better on train, at full and half steps|
|10-18|refused|xrp_d1_adx_directional_wide@v1|-|too few trades to check (each evolution under 100 on check)|
(+113 more → data/evolver/events.jsonl)

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-10-16T12:22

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
| decide.climb_invented.climb_score.z | 1.5 | - | 1.5 .. 2.5 |
| decide.climb_invented.climb_score.year_share | 0.6 | - | 0.6 .. 0.8 |
| decide.climb_invented.climb_score.cost_multiple | 1 | - | 1 .. 3 |
| decide.climb_invented.climb_score.n | 100 | - | 100 .. 1000 |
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
- screen.evolver.halving.eta: moved 2026-10-09: at most one step per 30 days
- decide.evolver_finding.online_fdr.alpha: 0 forward outcomes since the last move (needs 10)

## ACCOUNT 7d
trades 18 | E +1.21 | P/L +1,263 | best day +21.1R | worst -1.4R | gaps 41 (total 1h38m) | errors 363 (see HEALTH)
