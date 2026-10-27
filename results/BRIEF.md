# BRIEF 2026-10-27T07:45Z | window 03:45→07:45 | DEMO
STATUS  warn | eq 999,380 (+0.01% 4h, -620 since start; base 1,000,000 demo) | open 8 pos, risk 0.07% (656) | kill-DD 0.2/20%
NEEDS_ACTION yes
WHY 1 2 errors in the window (BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-placebo-eu_close_selloff_continuation_f-v6 → jobs/auto-placebo-eu_close_selloff_continuation_f-v6.md
WHY 3 job done er-strength-index-orb → jobs/er-strength-index-orb.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+20 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 0 | idle
JOBS    done auto-placebo-eu_close_selloff_continuation_f-v6, er-strength-index-orb | waiting 7 | running jobs | backfill cells done 8 | sweep variants tried 512
FORMS   confirmed - | needs data 4 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 1 | reconnects 2 | errors 2
DATA    last Trader row 10-27 07:26 | trades 152 | open 8
