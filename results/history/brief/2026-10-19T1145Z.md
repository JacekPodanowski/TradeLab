# BRIEF 2026-10-19T11:45Z | window 07:45→11:45 | DEMO
STATUS  error | eq 999,360 (-0.02% 4h, -640 since start; base 1,000,000 demo) | open 3 pos, risk 0.02% (243) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 11 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-regime-keltner_breakout-v12 → jobs/auto-regime-keltner_breakout-v12.md
WHY 3 job done auto-regime-xauusd_h4_donchian-v8 → jobs/auto-regime-xauusd_h4_donchian-v8.md
WHY 4 job done auto-stress-xauusd_h4_donchian-v8 → jobs/auto-stress-xauusd_h4_donchian-v8.md
WHY 5 job done wide-breakouts-year-strength-apex → jobs/wide-breakouts-year-strength-apex.md
WHY 6 job done wide-breakouts-year-strength-concretum → jobs/wide-breakouts-year-strength-concretum.md
Δ4h     trades 3 | R -3.04 | P/L -100 | W/L 0/3 | cost 0.01R/tr
BEST    -
WORST   keltner_breakout@v6 BTCUSD@H1 -1.0 | keltner_breakout@v9 BTCUSD@H1 -1.0 | keltner_breakout@v10 BTCUSD@H1 -1.0
NEAR    -
TF      best H1 -3.0 | worst H1 -3.0
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1
EVOLVER new - | promote - | retire - | refused 0 | idle
JOBS    done auto-regime-keltner_breakout-v12, auto-regime-xauusd_h4_donchian-v8, auto-stress-xauusd_h4_donchian-v8 | waiting 0 | running - | backfill cells done 0 | sweep variants tried 436
FORMS   confirmed - | needs data 17 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 2 | reconnects 9 | errors 11
DATA    last Trader row 10-19 11:23 | trades 105 | open 3
