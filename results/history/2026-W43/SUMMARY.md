# SUMMARY 2026-10-24 W43 | DEMO | eq 1,000,509 (+0.07% 7d, +509 since start; base 1,000,000 demo) | open risk 0.05% | up 98.9%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 28 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-SLIP|NAS100|slippage 3.8273 avg (7.7x the cost model)|
|W-LOWN|ger40_h1_dual_ma_long_trend@v6|4 trades in 10 days|
|W-LOWN|index_orb@v1|3 trades in 25 days|
|W-LOWN|index_orb@v2|4 trades in 17 days|
|W-LOWN|index_orb@v3|0 trades in 13 days|
|W-LOWN|index_orb@v4|3 trades in 11 days|
|W-LOWN|intraday_momentum@v1|4 trades in 25 days|
|W-LOWN|london_breakout@v1|0 trades in 25 days|
|W-LOWN|london_breakout_au@v1|0 trades in 25 days|
|W-LOWN|pdh_pdl_sweep@v1|5 trades in 25 days|
|W-LOWN|squeeze_breakout@v1|6 trades in 25 days|
|W-LOWN|supertrend_ema200_trend@v2|0 trades in 17 days|
|W-LOWN|supertrend_ema200_trend@v4|1 trades in 15 days|
|W-LOWN|supertrend_ema200_trend@v5|0 trades in 14 days|
|W-LOWN|supertrend_ema200_trend@v6|0 trades in 13 days|
(+5 more → BRIEF.md FLAGS)

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days; by order type and hour → COSTS.md)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|40|5|20|0.2x|0.09675|10|0.01|
|EURJPY|4|0.012|0.006|2.0x|-0.002|0.004|0.09|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPJPY|5|0.008|0.012|0.7x|5.6843e-15|0.008|0.09|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|GER40|9|0.5|1.2|0.4x|-0.055556|0.6|0.01|
|NAS100|22|0.9|1|0.9x|3.8273|0.5|0.04|
|USDJPY|11|0.002|0.003|0.7x|0.00090909|0.003|0.04|
(+2 more → data/trades.csv)

## BACKTESTS (backfill before the holdout; 3829 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|keltner_breakout@v12|BTCUSD@H4|3Y|35|+1.20|+0.45..+1.94|3.8|-3.6|n<100|
|keltner_breakout@v12|BTCUSD@H4|5Y|36|+1.15|+0.42..+1.88|3.7|-3.6|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.08|+0.20..+1.97|2.3|-18.4|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|5Y|32|+0.97|+0.09..+1.85|2.7|-5.3|n<100|
|ichimoku_tk_cloud@v2|XAUUSD@H1|1Y|60|+0.95|+0.37..+1.53|2.8|-4.9|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|10Y|72|+0.94|-0.65..+2.53|2.7|-11.2|n<100|
|concretum_donchian_trend_wide@v1|XAUUSD@H4|10Y|33|+0.85|-0.70..+2.40|2.0|-14.9|n<100|
|keltner_breakout@v5|XAUUSD@H1|1Y|89|+0.83|+0.38..+1.29|2.8|-8.2|n<100|
|xauusd_m1_momentum@v1|XAUUSD@M1|10Y|258015|-1.34|-1.34..-1.34|0.1|-346145.3|AVOID|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|3Y|32|-1.38|-1.51..-1.24|0.0|-44.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|5Y|32|-1.38|-1.51..-1.24|0.0|-44.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|10Y|35|-1.40|-1.53..-1.27|0.0|-49.0|n<100|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-18|refused|apex_180d_breakout_wide@v1|-|no evolution holds on check: at least the base's score there, on a total above 0|
|10-18|refused|xrp_d1_bb_breakout_wide@v1|-|no evolution: no step better on train, at full and half steps|
|10-18|refused|xrp_d1_adx_directional_wide@v1|-|too few trades to check (each evolution under 100 on check)|
|10-19|refused|index_orb@v5|-|no evolution: no step better on train, at full and half steps|
|10-19|refused|xauusd_h4_breakout_ema@v4|-|the base on train: 83 trades < 100|
|10-19|refused|xauusd_h4_donchian@v8|-|the base on train: 77 trades < 100|
|10-20|refused|gold_btc_dual_mom@v1|-|no evolution: no step better on train, at full and half steps|
|10-20|refused|crypto_multi_lookback_trend@v1|-|too few trades to check (each evolution under 100 on check)|
|10-20|refused|crypto_donchian_sma_trail_h4@v1|-|no evolution: no step better on train, at full and half steps|
|10-21|refused|band_ibs_daily_reversion@v1|-|no evolution: no step better on train, at full and half steps|
|10-21|refused|stoch_oversold_gold_h4@v1|-|no evolution: no step better on train, at full and half steps|
|10-21|refused|btc_asia_drift_us_open@v1|-|too few trades to check (each evolution under 100 on check)|
|10-21|refused|three_red_vol_reversion@v1|-|the base on train: 75 trades < 100|
|10-22|refused|eu_close_selloff_continuation_f@v1|-|too few trades to check (each evolution under 100 on check)|
|10-23|refused|xauusd_forecast_to_fill@v1|-|the climb finds as much on shuffled prices: gain +2.489R a trade; 2 of 9 shuffled paths at least as good (best +4.140), |
(+6 more → data/evolver/events.jsonl)

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-10-23T12:28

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
| decide.book_marginal.book_marginal.z | 1.3 | - | 1 .. 2 |
| decide.book_marginal.book_marginal.n | 100 | - | 100 .. 1000 |
| decide.book_marginal.book_marginal.q | 0.1 | - | 0.05 .. 0.2 |
| decide.climb_check.floor.n | 100 | - | 100 .. 1000 |
| decide.climb_noise.climb_noise.paths | 100 | - | 100 .. 1000 |
| decide.climb_noise.climb_noise.alpha | 0.02 | - | 0.01 .. 0.02 |
| decide.formation.floor.n | 100 | - | 100 .. 1000 |
| decide.formation.bh.q | 0.1 | - | 0.05 .. 0.2 |
| commit.promote.floor.n | 100 | - | 100 .. 1000 |
| commit.retire.floor.n | 30 | - | 30 .. 100 |
| commit.holdout.dsr.min | 0.95 | - | 0.9 .. 0.99 |
| commit.holdout.pbo.max | 0.2 | - | 0.05 .. 0.3 |

(cut at 120 lines → data/)
