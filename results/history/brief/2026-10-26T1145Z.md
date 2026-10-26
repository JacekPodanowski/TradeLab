# BRIEF 2026-10-26T11:45Z | window 07:45→11:45 | DEMO
STATUS  warn | eq 999,804 (-0.03% 4h, -196 since start; base 1,000,000 demo) | open 10 pos, risk 0.07% (725) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 new W-LOWN supertrend_ema200_trend@v12: 2 trades in 10 days → SUMMARY.md#flags
WHY 2 6 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 3 job done auto-placebo-eu_close_selloff_continuation_f-v4 → jobs/auto-placebo-eu_close_selloff_continuation_f-v4.md
WHY 4 job done auto-regime-eu_close_selloff_continuation_f-v4 → jobs/auto-regime-eu_close_selloff_continuation_f-v4.md
WHY 5 job done auto-stress-eu_close_selloff_continuation_f-v4 → jobs/auto-stress-eu_close_selloff_continuation_f-v4.md
WHY 6 job done trend-efficiency-keltner2 → jobs/trend-efficiency-keltner2.md
WHY 7 job done trend-efficiency-others → jobs/trend-efficiency-others.md
WHY 8 job refused trend-efficiency-keltner: 270 runs; one job may have at most 200 (split it, or fewer values) → jobs/trend-efficiency-keltner.md
Δ4h     trades 1 | R -0.18 | P/L -13 | W/L 0/1 | cost 0.01R/tr
BEST    -
WORST   supertrend_ema200_trend@v11 BTCUSD@H1 -0.2
NEAR    -
TF      best H1 -0.2 | worst H1 -0.2
FLAGS   new W-LOWN:supertrend_ema200_trend@v12 | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+17 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done auto-placebo-eu_close_selloff_continuation_f-v4, auto-regime-eu_close_selloff_continuation_f-v4, auto-stress-eu_close_selloff_continuation_f-v4 | refused trend-efficiency-keltner | waiting 0 | running - | backfill cells done 0 | sweep variants tried 490
FORMS   confirmed - | needs data 7 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 4 | errors 6
DATA    last Trader row 10-26 11:30 | trades 147 | open 10
