# BRIEF 2026-10-23T03:45Z | window 23:45→03:45 | DEMO
STATUS  warn | eq 1,000,145 (-0.02% 4h, +145 since start; base 1,000,000 demo) | open 6 pos, risk 0.05% (513) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 new W-LOWN index_orb@v4: 3 trades in 10 days → SUMMARY.md#flags
WHY 2 3 errors in the window (TRACK_ERROR, BROKER_LOST) → HEALTH.md#errors
WHY 3 job done auto-placebo-xauusd_forecast_to_fill-v1 → jobs/auto-placebo-xauusd_forecast_to_fill-v1.md
WHY 4 job done auto-regime-xauusd_forecast_to_fill-v1 → jobs/auto-regime-xauusd_forecast_to_fill-v1.md
WHY 5 job done auto-stress-xauusd_forecast_to_fill-v1 → jobs/auto-stress-xauusd_forecast_to_fill-v1.md
Δ4h     trades 4 | R -0.31 | P/L +71 | W/L 3/1 | cost 0.06R/tr
BEST    tokyo_fix_gotobi@v2 GBPJPY@M5 +0.3 | tokyo_fix_gotobi@v2 EURJPY@M5 +0.2 | tokyo_fix_gotobi@v2 USDJPY@M5 +0.2
WORST   keltner_breakout@v10 XAUUSD@H1 -1.0
NEAR    -
TF      best M5 +0.7 | worst H1 -1.0
FLAGS   new W-LOWN:index_orb@v4 | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1 (+5 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done auto-placebo-xauusd_forecast_to_fill-v1, auto-regime-xauusd_forecast_to_fill-v1, auto-stress-xauusd_forecast_to_fill-v1 | waiting 0 | running - | backfill cells done 8 | sweep variants tried 470
FORMS   confirmed - | needs data 17 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 2 | reconnects 1 | errors 3
DATA    last Trader row 10-23 03:18 | trades 140 | open 6
