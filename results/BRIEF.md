# BRIEF 2026-10-26T19:45Z | window 15:45→19:45 | DEMO
STATUS  warn | eq 999,567 (-0.01% 4h, -433 since start; base 1,000,000 demo) | open 10 pos, risk 0.08% (752) | kill-DD 0.2/20%
NEEDS_ACTION yes
WHY 1 job done auto-placebo-band_ibs_daily_reversion-v1 → jobs/auto-placebo-band_ibs_daily_reversion-v1.md
WHY 2 job done auto-placebo-crypto_donchian_trend-v2 → jobs/auto-placebo-crypto_donchian_trend-v2.md
WHY 3 job done auto-placebo-crypto_donchian_trend-v4 → jobs/auto-placebo-crypto_donchian_trend-v4.md
WHY 4 job done auto-placebo-eu_close_selloff_continuation_f-v1 → jobs/auto-placebo-eu_close_selloff_continuation_f-v1.md
WHY 5 job done auto-placebo-eu_close_selloff_continuation_f-v3 → jobs/auto-placebo-eu_close_selloff_continuation_f-v3.md
WHY 6 job done auto-placebo-eu_close_selloff_continuation_f-v5 → jobs/auto-placebo-eu_close_selloff_continuation_f-v5.md
WHY 7 job done auto-placebo-h_turnaround_tuesday-v1 → jobs/auto-placebo-h_turnaround_tuesday-v1.md
WHY 8 job done auto-placebo-index_orb-v6 → jobs/auto-placebo-index_orb-v6.md
WHY 9 job done auto-placebo-xauusd_h4_donchian-v2 → jobs/auto-placebo-xauusd_h4_donchian-v2.md
WHY 10 job done auto-placebo-xauusd_h4_donchian-v3 → jobs/auto-placebo-xauusd_h4_donchian-v3.md
WHY 11 job done auto-placebo-xauusd_h4_donchian-v7 → jobs/auto-placebo-xauusd_h4_donchian-v7.md
WHY 12 job done auto-regime-band_ibs_daily_reversion-v1 → jobs/auto-regime-band_ibs_daily_reversion-v1.md
WHY 13 job done auto-stress-index_orb-v6 → jobs/auto-stress-index_orb-v6.md
WHY 14 job refused auto-placebo-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-placebo-chandelier_exit_trend-v1.md
WHY 15 job refused auto-placebo-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-placebo-crypto_ma_momentum_d1-v1.md
WHY 16 job refused auto-placebo-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-placebo-crypto_multi_lookback_trend-v1.md
WHY 17 job refused auto-placebo-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-placebo-stoch_oversold_gold_h4-v1.md
WHY 18 job refused auto-regime-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-regime-chandelier_exit_trend-v1.md
WHY 19 job refused auto-regime-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-regime-crypto_ma_momentum_d1-v1.md
WHY 20 job refused auto-regime-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-regime-crypto_multi_lookback_trend-v1.md
WHY 21 job refused auto-regime-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-regime-stoch_oversold_gold_h4-v1.md
WHY 22 job refused auto-stress-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-stress-chandelier_exit_trend-v1.md
WHY 23 job refused auto-stress-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-stress-crypto_ma_momentum_d1-v1.md
WHY 24 job refused auto-stress-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-stress-crypto_multi_lookback_trend-v1.md
WHY 25 job refused auto-stress-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-stress-stoch_oversold_gold_h4-v1.md
WHY 26 job refused trend-efficiency-keltner: 270 runs; one job may have at most 200 (split it, or fewer values) → jobs/trend-efficiency-keltner.md
Δ4h     trades 2 | R -2.22 | P/L -229 | W/L 0/2 | cost 0.02R/tr
BEST    -
WORST   ger40_h1_dual_ma_long_trend@v7 GER40@H1 -1.1 | ger40_h1_dual_ma_long_trend@v6 GER40@H1 -1.1
NEAR    -
TF      best H1 -2.2 | worst H1 -2.2
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+17 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done auto-placebo-band_ibs_daily_reversion-v1, auto-placebo-crypto_donchian_trend-v2, auto-placebo-crypto_donchian_trend-v4 | refused auto-placebo-chandelier_exit_trend-v1, auto-placebo-crypto_ma_momentum_d1-v1, auto-placebo-crypto_multi_lookback_trend-v1 | waiting 15 | running jobs | backfill cells done 65 | sweep variants tried 494
FORMS   confirmed - | needs data 4 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 0 | errors 0
DATA    last Trader row 10-26 19:19 | trades 150 | open 10
