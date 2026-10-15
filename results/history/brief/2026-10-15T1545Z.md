# BRIEF 2026-10-15T15:45Z | window 11:45→15:45 | DEMO
STATUS  warn | eq 998,572 (-0.03% 4h, -1,428 since start; base 1,000,000 demo) | open 4 pos, risk 0.04% (394) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 18 errors in the window (BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-placebo-supertrend_ema200_trend-v11 → jobs/auto-placebo-supertrend_ema200_trend-v11.md
WHY 3 job done auto-placebo-tokyo_fix_gotobi-v2 → jobs/auto-placebo-tokyo_fix_gotobi-v2.md
WHY 4 job done auto-placebo-tokyo_fix_gotobi-v3 → jobs/auto-placebo-tokyo_fix_gotobi-v3.md
WHY 5 job done auto-regime-bb_rsi_mean_reversion_h4-v2 → jobs/auto-regime-bb_rsi_mean_reversion_h4-v2.md
WHY 6 job done auto-regime-ger40_four_ema_long-v2 → jobs/auto-regime-ger40_four_ema_long-v2.md
WHY 7 job done auto-regime-ger40_late_lunch_long-v1 → jobs/auto-regime-ger40_late_lunch_long-v1.md
WHY 8 job done auto-regime-gold_friday_calendar_long-v1 → jobs/auto-regime-gold_friday_calendar_long-v1.md
WHY 9 job done auto-regime-gold_h4_donchian_2r-v1 → jobs/auto-regime-gold_h4_donchian_2r-v1.md
WHY 10 job done auto-regime-ichimoku_gold_breakout-v1 → jobs/auto-regime-ichimoku_gold_breakout-v1.md
WHY 11 job done auto-regime-keltner_breakout-v7 → jobs/auto-regime-keltner_breakout-v7.md
WHY 12 job done auto-regime-keltner_d1_trend-v1 → jobs/auto-regime-keltner_d1_trend-v1.md
WHY 13 job done auto-regime-stoch_daily_breakout_xauusd_h1-v1 → jobs/auto-regime-stoch_daily_breakout_xauusd_h1-v1.md
WHY 14 job done auto-regime-tokyo_fix_gotobi-v1 → jobs/auto-regime-tokyo_fix_gotobi-v1.md
WHY 15 job done auto-regime-usdjpy_spx_selloff_rebound-v1 → jobs/auto-regime-usdjpy_spx_selloff_rebound-v1.md
WHY 16 job done auto-regime-volatility_regime_momentum-v1 → jobs/auto-regime-volatility_regime_momentum-v1.md
WHY 17 job done auto-regime-vwap_trend_pullback-v1 → jobs/auto-regime-vwap_trend_pullback-v1.md
WHY 18 job done auto-regime-xauusd_d1_regime_pullback-v1 → jobs/auto-regime-xauusd_d1_regime_pullback-v1.md
WHY 19 job done auto-regime-xauusd_h4_breakout_ema-v1 → jobs/auto-regime-xauusd_h4_breakout_ema-v1.md
WHY 20 job done auto-regime-xauusd_h4_donchian-v5 → jobs/auto-regime-xauusd_h4_donchian-v5.md
WHY 21 job done auto-stress-supertrend_ema200_trend-v11 → jobs/auto-stress-supertrend_ema200_trend-v11.md
WHY 22 job done auto-stress-tokyo_fix_gotobi-v2 → jobs/auto-stress-tokyo_fix_gotobi-v2.md
WHY 23 job done auto-stress-tokyo_fix_gotobi-v3 → jobs/auto-stress-tokyo_fix_gotobi-v3.md
WHY 24 job done gold-longs-d1-gate → jobs/gold-longs-d1-gate.md
WHY 25 job done keltner-d1-band-sweep → jobs/keltner-d1-band-sweep.md
WHY 26 job done keltner-d1-new-markets → jobs/keltner-d1-new-markets.md
WHY 27 job done tokyo-fix-hold-sweep → jobs/tokyo-fix-hold-sweep.md
WHY 28 job done vol-calm-gradient → jobs/vol-calm-gradient.md
WHY 29 job done vol-calm-gradient-slow → jobs/vol-calm-gradient-slow.md
WHY 30 job refused auto-regime-envelope_reversion_index-v1: indicators: sma_d already exists in envelope_reversion_index@v1: give the job's  → jobs/auto-regime-envelope_reversion_index-v1.md
Δ4h     trades 2 | R -0.33 | P/L -6 | W/L 1/1 | cost -0.01R/tr
BEST    supertrend_ema200_trend@v9 BTCUSD@H1 +0.7
WORST   supertrend_ema200_trend@v8 XAUUSD@H4 -1.0
NEAR    -
TF      best H1 +0.7 | worst H4 -1.0
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1, W-LOWN:pdh_pdl_sweep@v1
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done auto-placebo-supertrend_ema200_trend-v11, auto-placebo-tokyo_fix_gotobi-v2, auto-placebo-tokyo_fix_gotobi-v3 | refused auto-regime-envelope_reversion_index-v1 | waiting 0 | running - | backfill cells done 60 | sweep variants tried 191
FORMS   confirmed - | needs data 12 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 0 | reconnects 18 | errors 18
DATA    last Trader row 10-15 15:21 | trades 88 | open 4
