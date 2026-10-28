# BRIEF 2026-10-28T11:45Z | window 07:45→11:45 | DEMO
STATUS  warn | eq 998,668 (-0.01% 4h, -1,332 since start; base 1,000,000 demo) | open 10 pos, risk 0.07% (677) | kill-DD 0.2/20%
NEEDS_ACTION yes
WHY 1 2 errors in the window (BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-news-gold_friday_calendar_long-v3 → jobs/auto-news-gold_friday_calendar_long-v3.md
WHY 3 job done auto-news-keltner_d1_trend-v6 → jobs/auto-news-keltner_d1_trend-v6.md
WHY 4 job done auto-placebo-gold_friday_calendar_long-v3 → jobs/auto-placebo-gold_friday_calendar_long-v3.md
WHY 5 job done auto-placebo-keltner_d1_trend-v6 → jobs/auto-placebo-keltner_d1_trend-v6.md
WHY 6 job done auto-regime-gold_friday_calendar_long-v3 → jobs/auto-regime-gold_friday_calendar_long-v3.md
WHY 7 job done auto-regime-keltner_d1_trend-v6 → jobs/auto-regime-keltner_d1_trend-v6.md
WHY 8 job done auto-stress-gold_friday_calendar_long-v3 → jobs/auto-stress-gold_friday_calendar_long-v3.md
WHY 9 job done auto-stress-keltner_d1_trend-v6 → jobs/auto-stress-keltner_d1_trend-v6.md
WHY 10 job done vix-risk-off-trends → jobs/vix-risk-off-trends.md
WHY 11 job refused auto-placebo-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-placebo-chandelier_exit_trend-v1.md
WHY 12 job refused auto-placebo-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-placebo-crypto_ma_momentum_d1-v1.md
WHY 13 job refused auto-placebo-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-placebo-crypto_multi_lookback_trend-v1.md
WHY 14 job refused auto-placebo-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-placebo-stoch_oversold_gold_h4-v1.md
WHY 15 job refused auto-regime-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-regime-chandelier_exit_trend-v1.md
WHY 16 job refused auto-regime-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-regime-crypto_ma_momentum_d1-v1.md
WHY 17 job refused auto-regime-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-regime-crypto_multi_lookback_trend-v1.md
WHY 18 job refused auto-regime-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-regime-stoch_oversold_gold_h4-v1.md
WHY 19 job refused auto-stress-chandelier_exit_trend-v1: chandelier_exit_trend@v1: no file strategies/chandelier_exit_trend/v1.tsf.yaml → jobs/auto-stress-chandelier_exit_trend-v1.md
WHY 20 job refused auto-stress-crypto_ma_momentum_d1-v1: crypto_ma_momentum_d1@v1: no file strategies/crypto_ma_momentum_d1/v1.tsf.yaml → jobs/auto-stress-crypto_ma_momentum_d1-v1.md
WHY 21 job refused auto-stress-crypto_multi_lookback_trend-v1: crypto_multi_lookback_trend@v1: no file strategies/crypto_multi_lookback_trend/v → jobs/auto-stress-crypto_multi_lookback_trend-v1.md
WHY 22 job refused auto-stress-stoch_oversold_gold_h4-v1: stoch_oversold_gold_h4@v1: no file strategies/stoch_oversold_gold_h4/v1.tsf.yaml → jobs/auto-stress-stoch_oversold_gold_h4-v1.md
WHY 23 job refused trend-efficiency-keltner: 270 runs; one job may have at most 200 (split it, or fewer values) → jobs/trend-efficiency-keltner.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+25 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done auto-news-gold_friday_calendar_long-v3, auto-news-keltner_d1_trend-v6, auto-placebo-gold_friday_calendar_long-v3 | refused auto-placebo-chandelier_exit_trend-v1, auto-placebo-crypto_ma_momentum_d1-v1, auto-placebo-crypto_multi_lookback_trend-v1 | waiting 0 | running - | backfill cells done 45 | sweep variants tried 579
FORMS   confirmed - | needs data 4 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 4 | reconnects 2 | errors 2
DATA    last Trader row 10-28 11:17 | trades 163 | open 10
