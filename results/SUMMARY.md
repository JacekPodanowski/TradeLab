# SUMMARY 2026-10-13 W42 | DEMO | eq 998,675 (+0.01% 7d, -1,325 since start; base 1,000,000 demo) | open risk 0.02% | up 63.0%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant|st|N|WR|E|CI|PF|DD|E30|cost R|v|
|ema_pullback@v1|✕|15|40|-0.01|-0.59..+0.58|1.0|-5.2|-|0.05|n<100|
|rsi2_reversion@v1|✕|23|61|-0.01|-0.24..+0.23|1.0|-4.2|-|0.05|n<100|
|supertrend_adx@v1|✕|12|33|-0.24|-1.13..+0.66|0.4|-4.9|-|0.01|n<100|
|donchian_trend@v1|✕|10|10|-0.71|-1.31..-0.12|0.1|-7.1|-|0.02|n<100|
(N<10: 8 variants hidden → data/variants.csv)

## FLAGS
|code|item|detail|
|W-SLIP|NAS100|slippage 5.0588 avg (10.1x the cost model)|
|W-LOWN|index_orb@v1|3 trades in 14 days|
|W-LOWN|intraday_momentum@v1|4 trades in 14 days|
|W-LOWN|london_breakout@v1|0 trades in 14 days|
|W-LOWN|london_breakout_au@v1|0 trades in 14 days|
|W-LOWN|pdh_pdl_sweep@v1|5 trades in 14 days|
|W-LOWN|squeeze_breakout@v1|6 trades in 14 days|
|W-LOWN|vwap_reversion@v1|1 trades in 14 days|
|W-LOWN|zz_pending_check@v1|0 trades in 11 days|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N|spread|model|x|slip|model|cost R|
|BTCUSD|14|5|20|0.2x|0.49571|10|0.01|
|EURUSD|13|1e-05|2e-05|0.5x|3.1538e-05|2e-05|0.05|
|GBPUSD|9|2e-05|4e-05|0.5x|5.5556e-06|3e-05|0.05|
|NAS100|17|0.9|1|0.9x|5.0588|0.5|0.05|
|USDJPY|7|0.001|0.003|0.3x|0.0011429|0.003|0.04|
|XAUUSD|11|0.06|0.15|0.4x|-0.26455|0.1|0.01|
|XTIUSD|13|0.02|0.03|0.7x|0.0038462|0.02|0.02|

## BACKTESTS (backfill before the holdout; 1907 cells; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|
|ichimoku_tk_cloud@v1|XAUUSD@M30|1Y|85|+1.08|+0.20..+1.97|2.3|-18.4|n<100|
|crypto_donchian_trend@v1|ETHUSD@H4|5Y|32|+0.97|+0.09..+1.85|2.7|-5.3|n<100|
|ichimoku_tk_cloud@v2|XAUUSD@H1|1Y|60|+0.95|+0.37..+1.53|2.8|-4.9|n<100|
|crypto_ma_momentum_d1@v1|BTCUSD@H4|10Y|72|+0.94|-0.65..+2.53|2.7|-11.2|n<100|
|nas100_monday_ny_long@v1|NAS100@M1|1Y|52|+0.82|-0.67..+2.31|1.9|-17.8|n<100|
|ichimoku_tk_cloud@v2|XAUUSD@M30|1Y|115|+0.76|+0.29..+1.23|2.3|-10.1|FAV|
|crypto_donchian_trend@v2|ETHUSD@H4|5Y|34|+0.75|+0.04..+1.46|2.6|-5.2|n<100|
|ichimoku_tk_cloud@v1|XAUUSD@H1|1Y|46|+0.75|-0.05..+1.55|2.1|-7.8|n<100|
|ichimoku_cloud_confluence@v1|GER40@H4|1Y|35|-0.72|-1.29..-0.15|0.3|-25.3|n<100|
|xngusd_eia_pre_range_break@v1|XNGUSD@M15|1Y|45|-0.72|-0.95..-0.50|0.2|-35.2|n<100|
|xngusd_eia_pre_range_break@v1|XNGUSD@M15|10Y|345|-0.75|-0.83..-0.67|0.2|-258.0|AVOID|
|ichimoku_cloud_confluence@v1|XAUUSD@H1|1Y|98|-0.81|-1.13..-0.50|0.3|-79.7|n<100|

## EVOLUTION 7d
|when |event    |variant|change|why|
|10-13|refused|ger40_h1_dual_ma_long_trend@v5|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|rsi2_index_cfd_dip@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|three_down_close_50sma@v1|-|the base on train: 95 trades < 100|
|10-13|refused|ichimoku_dax_kumo@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|keltner_breakout@v3|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|vwap_trend_pullback@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|gold_friday_calendar_long@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|gold_friday_reversal@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|gold_turn_of_month@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|index_tom_quarter_end@v1|-|the base on train: 99 trades < 100|
|10-13|refused|crypto_ma_momentum_d1@v1|-|the base on train: 79 trades < 100|
|10-13|refused|keltner_breakout@v4|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|tokyo_fix_gotobi@v1|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|ger40_h1_dual_ma_long_trend@v6|-|no evolution: no step better on train, at full and half steps|
|10-13|refused|turtle_fixed_bracket@v2|-|no evolution: no step better on train, at full and half steps|
(+86 more → data/evolver/events.jsonl)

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
trades 6 | E -0.64 | P/L -328 | best day +0.8R | worst -2.5R | gaps 6 (total 61h07m) | errors 42 (see HEALTH)
