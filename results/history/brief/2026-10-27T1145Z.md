# BRIEF 2026-10-27T11:45Z | window 07:45→11:45 | DEMO
STATUS  warn | eq 999,559 (+0.02% 4h, -441 since start; base 1,000,000 demo) | open 8 pos, risk 0.07% (656) | kill-DD 0.2/20%
NEEDS_ACTION yes
WHY 1 7 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-regime-eu_close_selloff_continuation_f-v6 → jobs/auto-regime-eu_close_selloff_continuation_f-v6.md
WHY 3 job done auto-stress-eu_close_selloff_continuation_f-v6 → jobs/auto-stress-eu_close_selloff_continuation_f-v6.md
WHY 4 job done er-strength-keltner → jobs/er-strength-keltner.md
WHY 5 job done er-strength-supertrend → jobs/er-strength-supertrend.md
WHY 6 job done keltner-v14-new-markets → jobs/keltner-v14-new-markets.md
WHY 7 job done supertrend-v15-new-markets → jobs/supertrend-v15-new-markets.md
WHY 8 job done trend-efficiency-nas100-macd → jobs/trend-efficiency-nas100-macd.md
WHY 9 job refused auto-placebo-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-placebo-chandelier_exit_trend-v1.md
WHY 10 job refused auto-placebo-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-placebo-crypto_ma_momentum_d1-v1.md
WHY 11 job refused auto-placebo-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-placebo-crypto_multi_lookback_trend-v1.md
WHY 12 job refused auto-placebo-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-placebo-stoch_oversold_gold_h4-v1.md
WHY 13 job refused auto-regime-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-regime-chandelier_exit_trend-v1.md
WHY 14 job refused auto-regime-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-regime-crypto_ma_momentum_d1-v1.md
WHY 15 job refused auto-regime-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-regime-crypto_multi_lookback_trend-v1.md
WHY 16 job refused auto-regime-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-regime-stoch_oversold_gold_h4-v1.md
WHY 17 job refused auto-stress-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-stress-chandelier_exit_trend-v1.md
WHY 18 job refused auto-stress-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-stress-crypto_ma_momentum_d1-v1.md
WHY 19 job refused auto-stress-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-stress-crypto_multi_lookback_trend-v1.md
WHY 20 job refused auto-stress-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-stress-stoch_oversold_gold_h4-v1.md
WHY 21 job refused trend-efficiency-keltner: 270 runs; one job may have at most 200 (split it, or fewer values) → jobs/trend-efficiency-keltner.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+20 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 0 | idle
JOBS    done auto-regime-eu_close_selloff_continuation_f-v6, auto-stress-eu_close_selloff_continuation_f-v6, er-strength-keltner | refused auto-placebo-chandelier_exit_trend-v1, auto-placebo-crypto_ma_momentum_d1-v1, auto-placebo-crypto_multi_lookback_trend-v1 | waiting 0 | running - | backfill cells done 162 | sweep variants tried 521
FORMS   confirmed - | needs data 4 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 2 | reconnects 5 | errors 7
DATA    last Trader row 10-27 11:21 | trades 152 | open 8
