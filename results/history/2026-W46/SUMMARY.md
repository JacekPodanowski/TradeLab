# SUMMARY 2026-11-15 W46 | DEMO | eq 998,804 (+0.30% 7d, -1,196 since start; base 1,000,000 demo) | open risk 0.05% | up 99.2%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|index_orb@v4|◆|12|58|+1.73|-0.04..+3.50|5.2|-4.0|-|0.01|n<100|
|ger40_h1_dual_ma_long_trend@v6|★|13|31|+0.46|-0.71..+1.63|1.6|-6.3|-|0.01|n<100|
|tokyo_fix_gotobi@v3|◆|12|58|+0.22|-0.30..+0.74|2.8|-0.9|-|0.09|n<100|
|ger40_h1_dual_ma_long_trend@v7|◆|12|25|+0.17|-1.08..+1.42|1.2|-6.3|-|0.01|n<100|
|tokyo_fix_gotobi@v5|★|12|58|+0.13|-0.26..+0.52|2.5|-0.6|-|0.07|n<100|
|tokyo_fix_gotobi@v2|◆|15|67|+0.08|-0.54..+0.70|1.3|-2.9|-|0.10|n<100|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|tokyo_fix_gotobi@v4|◆|12|33|-0.10|-0.42..+0.23|0.5|-1.5|-|0.09|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|keltner_breakout@v10|◆|27|26|-0.35|-0.88..+0.19|0.5|-14.9|-|0.01|n<100|
|keltner_breakout@v9|◆|22|18|-0.58|-0.99..-0.17|0.3|-12.8|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 24 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-LOWN|index_orb@v1|3 trades in 47 days|
|W-LOWN|index_orb@v2|4 trades in 39 days|
|W-LOWN|index_orb@v3|0 trades in 35 days|
|W-LOWN|index_orb@v5|4 trades in 28 days|
|W-LOWN|index_orb@v6|2 trades in 20 days|
|W-LOWN|index_orb@v7|2 trades in 19 days|
|W-LOWN|intraday_momentum@v1|4 trades in 47 days|
|W-LOWN|keltner_breakout@v11|2 trades in 29 days|
|W-LOWN|keltner_breakout@v12|9 trades in 29 days|
|W-LOWN|keltner_breakout@v13|5 trades in 28 days|
|W-LOWN|keltner_breakout@v14|3 trades in 20 days|
|W-LOWN|keltner_breakout@v6|1 trades in 29 days|
|W-LOWN|london_breakout@v1|0 trades in 47 days|
|W-LOWN|london_breakout_au@v1|0 trades in 47 days|
|W-LOWN|pdh_pdl_sweep@v1|5 trades in 47 days|
(+20 more → BRIEF.md FLAGS)

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days; by order type and hour → COSTS.md)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|51|5|20|0.2x|0.64771|10|0.01|
|EURJPY|18|0.012|0.006|2.0x|-0.00038889|0.004|0.11|
|EURUSD|13|1e-05|2e-05|0.5x|-|2e-05|0.05|
|GBPJPY|18|0.009|0.012|0.8x|0.0005|0.008|0.10|
|GBPUSD|9|2e-05|4e-05|0.5x|-|3e-05|0.05|
|GER40|52|0.5|1.2|0.4x|-0.091837|0.6|0.01|
|NAS100|49|0.9|1|0.9x|-0.16429|0.5|0.02|
|USDJPY|25|0.002|0.003|0.7x|0.00066667|0.003|0.05|
(+2 more → data/trades.csv)

## BACKTESTS (backfill before the holdout; 6289 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|opex_third_friday_reversal@v1|US500@M1|3Y|35|+3.13|-2.37..+8.64|4.2|-23.8|n<100|
|opex_third_friday_reversal@v1|NAS100@M1|3Y|35|+2.63|-0.59..+5.85|3.9|-11.4|n<100|
|opex_third_friday_reversal@v1|US500@M1|5Y|58|+2.04|-1.33..+5.41|3.0|-38.5|n<100|
|opex_third_friday_reversal@v1|NAS100@M1|5Y|58|+1.86|-0.23..+3.96|3.0|-12.5|n<100|
|xrp_d1_bb_breakout_wide@v2|XRPUSD@H4|5Y|40|+1.70|-1.50..+4.91|3.2|-15.0|n<100|
|xrp_d1_bb_breakout_wide@v2|XRPUSD@H4|10Y|68|+1.33|-0.66..+3.31|2.5|-20.6|n<100|
|keltner_d1_trend@v8|BTCUSD@H4|3Y|30|+1.27|-0.39..+2.92|2.9|-6.5|n<100|
|keltner_d1_trend@v8|BTCUSD@H4|10Y|74|+1.25|+0.32..+2.18|2.7|-9.1|n<100|
|xauusd_m1_momentum@v1|XAUUSD@M1|10Y|258015|-1.34|-1.34..-1.34|0.1|-346145.3|AVOID|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|3Y|32|-1.38|-1.51..-1.24|0.0|-44.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|5Y|32|-1.38|-1.51..-1.24|0.0|-44.0|n<100|
|liquidity_sweep_mtf_xauusd@v1|XAUUSD@M1|10Y|35|-1.40|-1.53..-1.27|0.0|-49.0|n<100|

## EVOLUTION 7d
|when |event    |variant|change|why|
|11-09|refused|gap_down_continuation_ny_open@v1|-|too few trades to check (each evolution under 100 on check)|
|11-10|refused|rsi_breakout_above_70@v1|-|no evolution: no step better on train, at full and half steps|
|11-10|refused|first_15m_candle_direction@v1|-|no evolution: no step better on train, at full and half steps|
|11-10|refused|xauusd_vol_band_breakout@v1|-|no evolution: no step better on train, at full and half steps|
|11-11|refused|bernstein_sma18_reversal_m30@v1|-|no evolution: no step better on train, at full and half steps|
|11-11|refused|gold_seasonal_donchian@v1|-|no evolution: no step better on train, at full and half steps|
|11-12|refused|us_index_preopen_high_opening_drive@v1|-|no evolution holds on check: at least the base's score there, on a total above 0|

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-11-13T12:36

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
| decide.switch_better.switch_score.tol | 0.05 | - | 0 .. 0.1 |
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
