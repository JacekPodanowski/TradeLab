# BRIEF 2026-10-17T07:45Z | window 03:45→07:45 | DEMO
STATUS  warn | eq 999,728 (0.00% 4h, -272 since start; base 1,000,000 demo) | open 4 pos, risk 0.03% (284) | kill-DD 0.0/20%
NEEDS_ACTION yes
WHY 1 26 errors in the window (TRACK_ERROR, BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-regime-envelope_reversion_index-v1 → jobs/auto-regime-envelope_reversion_index-v1.md
WHY 3 job done auto-regime-golden_master-v10 → jobs/auto-regime-golden_master-v10.md
WHY 4 job done auto-regime-keltner_d1_trend-v4 → jobs/auto-regime-keltner_d1_trend-v4.md
WHY 5 job done gold-dollar-gate → jobs/gold-dollar-gate.md
WHY 6 job done keltner-v9-band-sweep → jobs/keltner-v9-band-sweep.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1, W-LOWN:pdh_pdl_sweep@v1
EVOLVER new - | promote - | retire - | refused 0 | searching h_ichimoku_tk_cloud@v1 (variants)
JOBS    done auto-regime-envelope_reversion_index-v1, auto-regime-golden_master-v10, auto-regime-keltner_d1_trend-v4 | waiting 3 | running jobs | backfill cells done 17 | sweep variants tried 274
FORMS   confirmed - | needs data 15 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 10 | errors 26
DATA    last Trader row 10-17 07:23 | trades 95 | open 4
