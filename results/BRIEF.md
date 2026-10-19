# BRIEF 2026-10-19T03:45Z | window 23:45→03:45 | DEMO
STATUS  error | eq 999,429 (-0.01% 4h, -571 since start; base 1,000,000 demo) | open 4 pos, risk 0.02% (196) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 21 errors in the window (TRACK_ERROR, BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-placebo-xauusd_h4_breakout_ema-v4 → jobs/auto-placebo-xauusd_h4_breakout_ema-v4.md
WHY 3 job done auto-regime-index_orb-v5 → jobs/auto-regime-index_orb-v5.md
WHY 4 job done auto-regime-supertrend_ema200_trend-v13 → jobs/auto-regime-supertrend_ema200_trend-v13.md
WHY 5 job done auto-regime-xauusd_h4_breakout_ema-v4 → jobs/auto-regime-xauusd_h4_breakout_ema-v4.md
WHY 6 job done auto-stress-xauusd_h4_breakout_ema-v4 → jobs/auto-stress-xauusd_h4_breakout_ema-v4.md
WHY 7 job done donchian-v7-target → jobs/donchian-v7-target.md
WHY 8 job done placebo-keltner-v13 → jobs/placebo-keltner-v13.md
WHY 9 job done stress-keltner-v13 → jobs/stress-keltner-v13.md
WHY 10 job done supertrend-v13-stop → jobs/supertrend-v13-stop.md
WHY 11 job refused wide-breakouts-year-strength: 360 runs; one job may have at most 200 (split it, or fewer values) → jobs/wide-breakouts-year-strength.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1
EVOLVER new - | promote - | retire - | refused 2 | idle
JOBS    done auto-placebo-xauusd_h4_breakout_ema-v4, auto-regime-index_orb-v5, auto-regime-supertrend_ema200_trend-v13 | refused wide-breakouts-year-strength | waiting 0 | running - | backfill cells done 4 | sweep variants tried 424
FORMS   confirmed - | needs data 16 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 3 | errors 21
DATA    last Trader row 10-19 03:18 | trades 102 | open 4
