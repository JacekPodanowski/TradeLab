# BRIEF 2026-10-16T15:45Z | window 11:45→15:45 | DEMO
STATUS  warn | eq 999,322 (+0.03% 4h, -678 since start; base 1,000,000 demo) | open 5 pos, risk 0.05% (453) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 23 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-placebo-keltner_breakout-v8 → jobs/auto-placebo-keltner_breakout-v8.md
WHY 3 job done auto-placebo-keltner_d1_trend-v3 → jobs/auto-placebo-keltner_d1_trend-v3.md
WHY 4 job done auto-placebo-supertrend_ema200_trend-v12 → jobs/auto-placebo-supertrend_ema200_trend-v12.md
WHY 5 job done auto-regime-keltner_breakout-v8 → jobs/auto-regime-keltner_breakout-v8.md
WHY 6 job done auto-regime-keltner_d1_trend-v3 → jobs/auto-regime-keltner_d1_trend-v3.md
WHY 7 job done auto-stress-keltner_breakout-v8 → jobs/auto-stress-keltner_breakout-v8.md
WHY 8 job done auto-stress-keltner_d1_trend-v3 → jobs/auto-stress-keltner_d1_trend-v3.md
WHY 9 job done auto-stress-supertrend_ema200_trend-v12 → jobs/auto-stress-supertrend_ema200_trend-v12.md
WHY 10 job done supertrend-gate-new-markets → jobs/supertrend-gate-new-markets.md
WHY 11 job done tokyo-fix-each-day → jobs/tokyo-fix-each-day.md
WHY 12 job done trend-mom12-gate → jobs/trend-mom12-gate.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1, W-LOWN:pdh_pdl_sweep@v1
EVOLVER new - | promote - | retire - | refused 2 | idle
JOBS    done auto-placebo-keltner_breakout-v8, auto-placebo-keltner_d1_trend-v3, auto-placebo-supertrend_ema200_trend-v12 | waiting 0 | running - | backfill cells done 42 | sweep variants tried 235
FORMS   confirmed - | needs data 14 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 17 | errors 23
DATA    last Trader row 10-16 15:26 | trades 91 | open 5
