# BRIEF 2026-11-05T03:45Z | window 23:45→03:45 | DEMO
STATUS  warn | eq 996,373 (+0.02% 4h, -3,627 since start; base 1,000,000 demo) | open 14 pos, risk 0.12% (1,209) | kill-DD 0.5/20%
NEEDS_ACTION yes
WHY 1 1 errors in the window (BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-stress-stagge_dax_turnaround-v1 → jobs/auto-stress-stagge_dax_turnaround-v1.md
WHY 3 job refused auto-stress-opex_third_friday_reversal-v1: opex_third_friday_reversal@v1: no file strategies/opex_third_friday_reversal/v1. → jobs/auto-stress-opex_third_friday_reversal-v1.md
Δ4h     trades 12 | R +7.82 | P/L +774 | W/L 11/1 | cost 0.08R/tr
BEST    tokyo_fix_gotobi@v2 GBPJPY@M5 +1.2 | tokyo_fix_gotobi@v3 GBPJPY@M5 +1.1 | tokyo_fix_gotobi@v2 USDJPY@M5 +1.1
WORST   tokyo_fix_gotobi@v4 EURJPY@M5 -0.1
NEAR    -
TF      best M5 +7.8 | worst M5 +7.8
FLAGS   new - | open W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3, W-LOWN:index_orb@v4, W-LOWN:index_orb@v5 (+26 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 2 | idle
JOBS    done auto-stress-stagge_dax_turnaround-v1 | refused auto-stress-opex_third_friday_reversal-v1 | waiting 0 | running - | backfill cells done 76 | sweep variants tried 615
FORMS   confirmed - | needs data 5 | rejected 1 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 1 | errors 1
DATA    last Trader row 11-05 03:23 | trades 230 | open 14
