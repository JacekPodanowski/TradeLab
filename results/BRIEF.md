# BRIEF 2026-10-26T23:45Z | window 19:45→23:45 | DEMO
STATUS  warn | eq 999,489 (-0.01% 4h, -511 since start; base 1,000,000 demo) | open 8 pos, risk 0.07% (656) | kill-DD 0.2/20%
NEEDS_ACTION yes
WHY 1 new W-LOWN keltner_breakout@v6: 1 trades in 10 days → SUMMARY.md#flags
WHY 2 10 errors in the window (TRACK_ERROR, BROKER_LOST) → HEALTH.md#errors
WHY 3 job done auto-regime-crypto_donchian_trend-v4 → jobs/auto-regime-crypto_donchian_trend-v4.md
WHY 4 job done auto-regime-eu_close_selloff_continuation_f-v5 → jobs/auto-regime-eu_close_selloff_continuation_f-v5.md
WHY 5 job done auto-regime-h_turnaround_tuesday-v1 → jobs/auto-regime-h_turnaround_tuesday-v1.md
WHY 6 job done auto-regime-w52wh_long-v1 → jobs/auto-regime-w52wh_long-v1.md
WHY 7 job done auto-stress-band_ibs_daily_reversion-v1 → jobs/auto-stress-band_ibs_daily_reversion-v1.md
WHY 8 job done auto-stress-crypto_donchian_trend-v2 → jobs/auto-stress-crypto_donchian_trend-v2.md
WHY 9 job done auto-stress-crypto_donchian_trend-v4 → jobs/auto-stress-crypto_donchian_trend-v4.md
WHY 10 job done auto-stress-eu_close_selloff_continuation_f-v1 → jobs/auto-stress-eu_close_selloff_continuation_f-v1.md
WHY 11 job done auto-stress-eu_close_selloff_continuation_f-v3 → jobs/auto-stress-eu_close_selloff_continuation_f-v3.md
WHY 12 job done auto-stress-eu_close_selloff_continuation_f-v5 → jobs/auto-stress-eu_close_selloff_continuation_f-v5.md
WHY 13 job done auto-stress-h_turnaround_tuesday-v1 → jobs/auto-stress-h_turnaround_tuesday-v1.md
WHY 14 job done auto-stress-w52wh_long-v1 → jobs/auto-stress-w52wh_long-v1.md
WHY 15 job done auto-stress-xauusd_h4_donchian-v2 → jobs/auto-stress-xauusd_h4_donchian-v2.md
WHY 16 job done auto-stress-xauusd_h4_donchian-v3 → jobs/auto-stress-xauusd_h4_donchian-v3.md
WHY 17 job done auto-stress-xauusd_h4_donchian-v7 → jobs/auto-stress-xauusd_h4_donchian-v7.md
Δ4h     trades 2 | R -2.38 | P/L -113 | W/L 0/2 | cost 0.01R/tr
BEST    -
WORST   keltner_breakout@v9 GER40@H1 -1.2 | keltner_breakout@v10 GER40@H1 -1.2
NEAR    -
TF      best H1 -2.4 | worst H1 -2.4
FLAGS   new W-LOWN:keltner_breakout@v6 | open W-SLIP:NAS100, W-LOWN:ger40_h1_dual_ma_long_trend@v6, W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3 (+18 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 0 | idle
JOBS    done auto-regime-crypto_donchian_trend-v4, auto-regime-eu_close_selloff_continuation_f-v5, auto-regime-h_turnaround_tuesday-v1 | waiting 0 | running - | backfill cells done 99 | sweep variants tried 510
FORMS   confirmed - | needs data 4 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 3 | errors 10
DATA    last Trader row 10-26 23:23 | trades 152 | open 8
