# BRIEF 2026-10-28T15:45Z | window 11:45→15:45 | DEMO
STATUS  warn | eq 998,177 (-0.05% 4h, -1,823 since start; base 1,000,000 demo) | open 6 pos, risk 0.05% (513) | kill-DD 0.3/20%
NEEDS_ACTION yes
WHY 1 2 errors in the window (BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-news-tokyo_fix_gotobi_fade-v1 → jobs/auto-news-tokyo_fix_gotobi_fade-v1.md
WHY 3 job done auto-placebo-tokyo_fix_gotobi_fade-v1 → jobs/auto-placebo-tokyo_fix_gotobi_fade-v1.md
WHY 4 job done auto-regime-tokyo_fix_gotobi_fade-v1 → jobs/auto-regime-tokyo_fix_gotobi_fade-v1.md
WHY 5 job done auto-stress-tokyo_fix_gotobi_fade-v1 → jobs/auto-stress-tokyo_fix_gotobi_fade-v1.md
Δ4h     trades 4 | R -1.12 | P/L -46 | W/L 0/4 | cost 0.00R/tr
BEST    -
WORST   keltner_breakout@v9 NAS100@H1 -0.3 | keltner_breakout@v13 NAS100@H1 -0.3 | keltner_breakout@v14 NAS100@H1 -0.3
NEAR    -
TF      best H1 -1.1 | worst H1 -1.1
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+25 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done auto-news-tokyo_fix_gotobi_fade-v1, auto-placebo-tokyo_fix_gotobi_fade-v1, auto-regime-tokyo_fix_gotobi_fade-v1 | waiting 0 | running - | backfill cells done 70 | sweep variants tried 585
FORMS   confirmed - | needs data 5 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 2 | errors 2
DATA    last Trader row 10-28 15:21 | trades 167 | open 6
