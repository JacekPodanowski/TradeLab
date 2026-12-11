# SUMMARY 2026-11-08 W45 | DEMO | eq 995,726 (-0.17% 7d, -4,274 since start; base 1,000,000 demo) | open risk 0.03% | up 97.1%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|ger40_h1_dual_ma_long_trend@v6|★|11|18|-0.21|-1.29..+0.87|0.8|-6.3|-|0.01|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|keltner_breakout@v9|◆|17|18|-0.60|-0.99..-0.21|0.2|-11.4|-|0.01|n<100|
|keltner_breakout@v10|◆|20|20|-0.60|-0.95..-0.25|0.2|-13.2|-|0.01|n<100|
|ger40_h1_dual_ma_long_trend@v7|◆|10|10|-0.63|-1.60..+0.34|0.4|-6.3|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 29 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-LOWN|index_orb@v1|3 trades in 40 days|
|W-LOWN|index_orb@v2|4 trades in 32 days|
|W-LOWN|index_orb@v3|0 trades in 28 days|
|W-LOWN|index_orb@v4|9 trades in 26 days|
|W-LOWN|index_orb@v5|3 trades in 21 days|
|W-LOWN|index_orb@v6|2 trades in 13 days|
|W-LOWN|index_orb@v7|2 trades in 12 days|
|W-LOWN|intraday_momentum@v1|4 trades in 40 days|
|W-LOWN|keltner_breakout@v11|2 trades in 22 days|
|W-LOWN|keltner_breakout@v12|6 trades in 22 days|
|W-LOWN|keltner_breakout@v13|5 trades in 21 days|
|W-LOWN|keltner_breakout@v14|3 trades in 13 days|
|W-LOWN|keltner_breakout@v6|1 trades in 22 days|
|W-LOWN|london_breakout@v1|0 trades in 40 days|
|W-LOWN|london_breakout_au@v1|0 trades in 40 days|
(+25 more → BRIEF.md FLAGS)

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days; by order type and hour → COSTS.md)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|51|5|20|0.2x|0.28077|10|0.01|
|EURJPY|13|0.012|0.006|2.0x|-0.00053846|0.004|0.11|
|EURUSD|13|1e-05|2e-05|0.5x|-|2e-05|0.05|
|GBPJPY|13|0.009|0.012|0.8x|0.00076923|0.008|0.11|
|GBPUSD|9|2e-05|4e-05|0.5x|-|3e-05|0.05|
|GER40|39|0.5|1.2|0.4x|0.012821|0.6|0.01|
|NAS100|41|0.9|1|0.9x|-0.252|0.5|0.02|
|USDJPY|20|0.002|0.003|0.7x|0.00069231|0.003|0.05|
(+2 more → data/trades.csv)

## BACKTESTS (backfill before the holdout; 5776 cells; best 8 / worst 4 by E, N≥30; iid CI)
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
|11-02|refused|keltner_d1_trend@v8|-|no evolution: no step better on train, at full and half steps|
|11-03|refused|macd_4h_rhythm@v1|-|too few trades to check (each evolution under 100 on check)|
|11-04|refused|usdjpy_h1_donchian_engine@v1|-|no evolution holds on check: at least the base's score there, on a total above 0|
|11-04|refused|first_hour_range_continuation@v1|-|the base on train: 73 trades < 100|
|11-04|refused|btc_h1_macd_d1_trend@v1|-|too few trades to check (each evolution under 100 on check)|
|11-04|refused|xauusd_h4_donchian_ema200@v1|-|no evolution: no step better on train, at full and half steps|
|11-05|refused|stagge_dax_turnaround@v1|-|too few trades to check (each evolution under 100 on check)|
|11-05|refused|rsi2_us_index_dip@v1|-|no evolution: nothing left to change|
|11-05|refused|aroon_bb_dip_scalp@v1|-|no evolution holds on check: at least the base's score there, on a total above 0|
|11-06|refused|nas100_floor_pivot_bounce@v1|-|no evolution: no step better on train, at full and half steps|
|11-07|refused|noise_area_breakout_short_nas100@v1|-|no evolution: no step better on train, at full and half steps|
|11-08|refused|premarket_move_fade_us_index@v1|-|too few trades to check (each evolution under 100 on check)|
|11-08|refused|xauusd_friday_drift_long@v1|-|the climb finds as much on shuffled prices: gain +1.178R a trade; 2 of 7 shuffled paths at least as good (best +1.720), |

## EVIDENCE
forward outcomes (tier-2 winners on the demo): good 0, bad 0; calibrator last run 2026-11-06T12:34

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
(cut at 120 lines → data/)
