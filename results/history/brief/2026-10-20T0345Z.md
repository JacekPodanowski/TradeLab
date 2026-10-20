# BRIEF 2026-10-20T03:45Z | window 23:45→03:45 | DEMO
STATUS  warn | eq 999,363 (0.00% 4h, -637 since start; base 1,000,000 demo) | open 8 pos, risk 0.07% (721) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 5 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-regime-tokyo_fix_gotobi-v5 → jobs/auto-regime-tokyo_fix_gotobi-v5.md
WHY 3 job done crypto-breaks-year-strength → jobs/crypto-breaks-year-strength.md
Δ4h     trades 9 | R -0.98 | P/L -112 | W/L 0/9 | cost 0.08R/tr
BEST    -
WORST   tokyo_fix_gotobi@v3 EURJPY@M5 -0.2 | tokyo_fix_gotobi@v5 EURJPY@M5 -0.2 | tokyo_fix_gotobi@v3 GBPJPY@M5 -0.2
NEAR    -
TF      best M5 -1.0 | worst M5 -1.0
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1
EVOLVER new - | promote - | retire - | refused 0 | idle
JOBS    done auto-regime-tokyo_fix_gotobi-v5, crypto-breaks-year-strength | waiting 0 | running - | backfill cells done 0 | sweep variants tried 444
FORMS   confirmed - | needs data 17 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 4 | errors 5
DATA    last Trader row 10-20 03:20 | trades 114 | open 8
