# BRIEF 2026-10-17T03:45Z | window 23:45→03:45 | DEMO
STATUS  warn | eq 999,765 (0.00% 4h, -235 since start; base 1,000,000 demo) | open 4 pos, risk 0.03% (284) | kill-DD 0.0/20%
NEEDS_ACTION yes
WHY 1 31 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-placebo-h_ichimoku_tk_cloud-v1 → jobs/auto-placebo-h_ichimoku_tk_cloud-v1.md
WHY 3 job done auto-placebo-keltner_breakout-v10 → jobs/auto-placebo-keltner_breakout-v10.md
WHY 4 job done auto-placebo-keltner_breakout-v9 → jobs/auto-placebo-keltner_breakout-v9.md
WHY 5 job done auto-placebo-keltner_d1_trend-v4 → jobs/auto-placebo-keltner_d1_trend-v4.md
WHY 6 job done auto-regime-h_ichimoku_tk_cloud-v1 → jobs/auto-regime-h_ichimoku_tk_cloud-v1.md
WHY 7 job done auto-stress-h_ichimoku_tk_cloud-v1 → jobs/auto-stress-h_ichimoku_tk_cloud-v1.md
WHY 8 job done auto-stress-keltner_breakout-v10 → jobs/auto-stress-keltner_breakout-v10.md
WHY 9 job done auto-stress-keltner_breakout-v9 → jobs/auto-stress-keltner_breakout-v9.md
WHY 10 job done auto-stress-keltner_d1_trend-v4 → jobs/auto-stress-keltner_d1_trend-v4.md
WHY 11 job done keltner-gate-new-markets → jobs/keltner-gate-new-markets.md
WHY 12 job done trend-mom-gate-length → jobs/trend-mom-gate-length.md
WHY 13 job done trend-mom12-rescue-a → jobs/trend-mom12-rescue-a.md
WHY 14 job done trend-mom12-rescue-b → jobs/trend-mom12-rescue-b.md
WHY 15 job refused auto-regime-keltner_d1_trend-v4: indicators: mom_d already exists in keltner_d1_trend@v4: give the job's another  → jobs/auto-regime-keltner_d1_trend-v4.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1, W-LOWN:pdh_pdl_sweep@v1
EVOLVER new - | promote - | retire - | refused 0 | searching h_ichimoku_tk_cloud@v1 (variants)
JOBS    done auto-placebo-h_ichimoku_tk_cloud-v1, auto-placebo-keltner_breakout-v10, auto-placebo-keltner_breakout-v9 | refused auto-regime-keltner_d1_trend-v4 | waiting 0 | running evolver | backfill cells done 178 | sweep variants tried 257
FORMS   confirmed - | needs data 14 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 22 | errors 31
DATA    last Trader row 10-17 03:19 | trades 95 | open 4
