# BRIEF 2026-11-01T11:45Z | window 07:45→11:45 | DEMO
STATUS  warn | eq 997,421 (0.00% 4h, -2,579 since start; base 1,000,000 demo) | open 6 pos, risk 0.05% (513) | kill-DD 0.4/20%
NEEDS_ACTION yes
WHY 1 2 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-news-xrp_d1_bb_breakout_wide-v2 → jobs/auto-news-xrp_d1_bb_breakout_wide-v2.md
WHY 3 job done auto-placebo-xrp_d1_bb_breakout_wide-v2 → jobs/auto-placebo-xrp_d1_bb_breakout_wide-v2.md
WHY 4 job done auto-regime-xrp_d1_bb_breakout_wide-v2 → jobs/auto-regime-xrp_d1_bb_breakout_wide-v2.md
WHY 5 job done auto-stress-xrp_d1_bb_breakout_wide-v2 → jobs/auto-stress-xrp_d1_bb_breakout_wide-v2.md
WHY 6 job refused keltner-d1-v7-stop-sweep: params: sl_datr = 0.75, 1.25, 1.5 is outside its evolution.tune range {'min': 0. → jobs/keltner-d1-v7-stop-sweep.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+27 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 0 | idle
JOBS    done auto-news-xrp_d1_bb_breakout_wide-v2, auto-placebo-xrp_d1_bb_breakout_wide-v2, auto-regime-xrp_d1_bb_breakout_wide-v2 | refused keltner-d1-v7-stop-sweep | waiting 0 | running - | backfill cells done 30 | sweep variants tried 597
FORMS   confirmed - | needs data 5 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 4 | reconnects 1 | errors 2
DATA    last Trader row 11-01 11:19 | trades 209 | open 6
